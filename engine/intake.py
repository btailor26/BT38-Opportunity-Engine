"""Shared pre-research gate for the existing BT38 prospect engine.

Raw index hits are suggestions, never verified leads. Nothing here performs a
search, sends a message, or mutates prospect history.
"""
import json
import re
import unicodedata
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
COMMUNITY = ('reddit.com', 'community.shopify.com')
SOCIAL = ('linkedin.com', 'facebook.com', 'instagram.com', 'tiktok.com', 'youtube.com', 'youtu.be', 'x.com', 'twitter.com', 'threads.com', 'threads.net', 'bsky.app')
TRACKERS = {'fbclid', 'gclid', 'igshid', 'si', 'mc_cid', 'mc_eid'}
JOB_PATH = re.compile(r'/(?:jobs?|careers?|vacancies|vacancy|recruitment|job-openings)(?:/|$)', re.I)
JOB_TITLE = re.compile(r'\b(?:we(?:\x27re| are) hiring|apply (?:now|for this role)|job vacancy|recruitment agency|recruiter|job opening|now hiring|job opportunity)\b', re.I)

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def norm(value):
    text = unicodedata.normalize('NFKD', str(value or '')).casefold()
    return ''.join(c for c in text if c.isascii() and c.isalnum())

def host(value):
    if not isinstance(value, str) or not value.strip():
        return ''
    try:
        u = urlsplit(value if '://' in value else 'https://' + value)
        if u.scheme not in ('http', 'https') or u.username or u.password:
            return ''
        return (u.hostname or '').lower().removeprefix('www.')
    except ValueError:
        return ''

def domain_is(value, suffix):
    return value == suffix or value.endswith('.' + suffix)

def source_key(value):
    if not isinstance(value, str):
        return ''
    try:
        u = urlsplit(value)
        h = host(value)
        if not h or u.scheme not in ('http', 'https'):
            return ''
        if domain_is(h, 'community.shopify.com'):
            m = re.match(r'^/t/[^/]+/(\d+)', u.path)
            if m:
                return f'https://community.shopify.com/t/{m.group(1)}'
        if domain_is(h, 'reddit.com'):
            m = re.search(r'/comments/([^/]+)', u.path)
            if m:
                return f'https://reddit.com/comments/{m.group(1)}'
        if domain_is(h, 'linkedin.com'):
            m = re.search(r'(?:activity[-:]|urn:li:activity:)(\d+)', u.path)
            if m:
                return f'https://linkedin.com/activity/{m.group(1)}'
        params = sorted((k, v) for k, v in parse_qsl(u.query, keep_blank_values=True)
                        if not k.lower().startswith('utm_') and k.lower() not in TRACKERS)
        return urlunsplit(('https', h, u.path.rstrip('/') or '/', urlencode(params), ''))
    except ValueError:
        return ''

def keys(row):
    names = {norm(row.get('company'))} | {norm(a) for a in row.get('aliases', []) if isinstance(a, str)}
    # Official company website, never a LinkedIn/Shopify platform or a guessed email.
    domains = {host(row.get('website')), host(row.get('company_website'))}
    domains = {h for h in domains if h and not any(domain_is(h, s) for s in SOCIAL + COMMUNITY + ('shopify.com',))}
    urls = {source_key(row.get(k)) for k in ('source_url', 'url', 'original_post_url', 'source')}
    return names - {''}, domains, urls - {''}

class Memory:
    def __init__(self, prospects=(), remembered=(), excluded=()):
        self.entries = [(r, 'DUPLICATE') for r in prospects if isinstance(r, dict)]
        self.entries += [(r, 'DUPLICATE') for r in remembered if isinstance(r, dict)]
        self.entries += [(r if isinstance(r, dict) else {'company': r}, 'EXCLUDED') for r in excluded]
        self._index = []
        for r, decision in self.entries:
            self._index.append((keys(r), r, decision))

    @classmethod
    def from_root(cls, root=ROOT):
        state = read_json(root / 'data/prospects.json')
        excluded = read_json(root / 'data/exclusions.json')
        p = root / 'data/research_memory.json'
        remembered = read_json(p).get('remembered', []) if p.exists() else []
        return cls(state['prospects'], remembered, excluded['companies'])

    def add(self, record):
        self._index.append((keys(record), record, 'DUPLICATE'))

    def match(self, candidate):
        names, domains, urls = keys(candidate)
        # A source URL on an official company domain is a useful pre-research
        # match, but generic social/platform URL hosts are not company identity.
        source_hosts = {host(u) for u in urls}
        for (rn, rd, ru), rec, decision in sorted(self._index, key=lambda x: x[2] != 'EXCLUDED'):
            why = None
            if names & rn:
                why = 'company or trading-name alias'
            elif urls & ru:
                why = 'original source / event URL'
            elif any(domain_is(a, b) or domain_is(b, a) for a in domains for b in rd):
                why = 'official company website'
            elif any(domain_is(a, b) for a in source_hosts for b in rd):
                why = 'source is an already known company website'
            if why:
                return {'decision': decision, 'reason': why, 'known_company': rec.get('company'),
                        'known_status': rec.get('status', 'REMEMBERED'),
                        'next': 'review only for materially changed evidence; never present as new'}
        return None

def review(candidate, memory, policy, today=None, allow_recruitment=False):
    """Return routing decision before expensive research or drafting."""
    today = today or datetime.now(timezone.utc).date()
    known = memory.match(candidate)
    if known:
        return known
    url = candidate.get('source_url') or candidate.get('url') or ''
    h = host(url)
    try:
        path = urlsplit(url).path if isinstance(url, str) else ''
    except ValueError:
        return {'decision': 'RESEARCH_REQUIRED', 'reason': 'invalid original source URL'}
    typ = str(candidate.get('source_type', '')).casefold()
    title = str(candidate.get('title') or candidate.get('opportunity') or '')
    if not allow_recruitment and (typ in {'recruitment', 'vacancy', 'job', 'job listing', 'recruiter_immediate_contract'} or JOB_PATH.search(path) or JOB_TITLE.search(title)):
        return {'decision': 'REJECTED', 'reason': 'recruitment excluded from this commercial-intelligence run'}
    if any(domain_is(h, s) for s in COMMUNITY) and not (candidate.get('identity_verified') is True and candidate.get('contact_source')):
        return {'decision': 'CONTENT_RESEARCH_ONLY', 'reason': 'community problem without verified business identity and official contact route'}
    if domain_is(h, 'linkedin.com') and not re.match(r'^/(posts|feed/update|pulse)/', path):
        return {'decision': 'HOLD', 'reason': 'original LinkedIn post URL required'}
    if not source_key(url):
        return {'decision': 'RESEARCH_REQUIRED', 'reason': 'direct original source URL required'}
    primary_date = candidate.get('verified_publication_timestamp') or candidate.get('verified_trigger_date')
    if not primary_date:
        return {'decision': 'RESEARCH_REQUIRED', 'reason': 'verify primary trigger date from original source; index dates are not proof'}
    try:
        published = date.fromisoformat(str(primary_date)[:10])
    except ValueError:
        return {'decision': 'RESEARCH_REQUIRED', 'reason': 'unusable primary trigger date'}
    age = (today - published).days
    window = policy['search_scope']['default_opportunity_window_days']
    if not 0 <= age <= window:
        return {'decision': 'REJECTED', 'reason': f'primary trigger outside existing {window}-day window'}
    if not candidate.get('company') or candidate.get('identity_verified') is not True:
        return {'decision': 'RESEARCH_REQUIRED', 'reason': 'verify business identity'}
    if candidate.get('live_status_verified') is not True:
        return {'decision': 'RESEARCH_REQUIRED', 'reason': 'verify the original opportunity remains live'}
    return {'decision': 'READY_FOR_QUALIFICATION', 'reason': 'preflight passed; existing four gates and due diligence still apply'}


def review_index_hits(hits, memory, policy):
    rows = []
    for hit in hits:
        if not isinstance(hit, dict):
            continue
        # AI company names are suggestions only. They can prevent a duplicate
        # but cannot establish company identity, freshness, or a contact gate.
        candidate = dict(hit)
        if not candidate.get('company') and isinstance(candidate.get('ai'), dict):
            candidate['company'] = candidate['ai'].get('company')
        rows.append({'title': hit.get('title'), 'url': hit.get('url'), **review(candidate, memory, policy)})
    return rows
