import json, unittest, tempfile, shutil
from datetime import date
from pathlib import Path
from engine.intake import Memory, review, review_index_hits, source_key
from engine import engine

ROOT=Path(__file__).resolve().parents[1]
POLICY=json.loads((ROOT/'config/policy.json').read_text())
TODAY=date(2026,12,18)

class IntakeTests(unittest.TestCase):
    def test_live_history_and_user_reported_duplicate(self):
        m=Memory.from_root(ROOT)
        for item in ({'company':'Workplace Worksafe'}, {'company':'Supamax Ltd'},
                     {'company':'Any trading name','website':'https://johngrussell.co.uk/'},
                     {'url':'https://www.johngrussell.co.uk/procurement/?utm_source=example'}):
            self.assertEqual(review(item,m,POLICY,TODAY)['decision'],'DUPLICATE')
    def test_candidate_alias_and_exclusion(self):
        m=Memory([{'company':'Original'}], excluded=['Excluded Company'])
        self.assertEqual(review({'company':'Alternate','aliases':['Original']},m,POLICY,TODAY)['decision'],'DUPLICATE')
        self.assertEqual(review({'company':'Excluded Company'},m,POLICY,TODAY)['decision'],'EXCLUDED')
    def test_same_community_thread(self):
        a='https://community.shopify.com/t/example/123?page=2'
        b='https://community.shopify.com/t/example/123'
        self.assertEqual(source_key(a),source_key(b))
        self.assertEqual(review({'url':a},Memory(remembered=[{'url':b}]),POLICY,TODAY)['decision'],'DUPLICATE')
    def test_excluded_recruitment_and_old_active_trigger(self):
        m=Memory()
        self.assertEqual(review({'url':'https://linkedin.com/jobs/view/123'},m,POLICY,TODAY)['decision'],'REJECTED')
        self.assertEqual(review({'company':'Unseen','url':'https://example.com/notice','verified_trigger_date':'2026-09-28','live_status_verified':True},m,POLICY,TODAY)['decision'],'REJECTED')
    def test_community_index_and_linkedin(self):
        m=Memory()
        self.assertEqual(review({'url':'https://reddit.com/r/shopify/comments/123/example/'},m,POLICY,TODAY)['decision'],'CONTENT_RESEARCH_ONLY')
        self.assertEqual(review({'url':'https://linkedin.com/in/example'},m,POLICY,TODAY)['decision'],'HOLD')
        self.assertEqual(review({'url':'https://example.com','index_published_date':'2026-12-18'},m,POLICY,TODAY)['decision'],'RESEARCH_REQUIRED')
    def test_discovery_report_real_memory_no_contact_ready(self):
        hits=[{'title':'WMS notice','url':'https://www.johngrussell.co.uk/procurement/'},
              {'title':'Recruiter','url':'https://linkedin.com/jobs/view/1'},
              {'title':'New topic','url':'https://reddit.com/r/shopify/comments/123/example/'}]
        reviewed=review_index_hits(hits,Memory.from_root(ROOT),POLICY)
        self.assertEqual([x['decision'] for x in reviewed],['DUPLICATE','REJECTED','CONTENT_RESEARCH_ONLY'])
    def test_existing_engine_holds_incomplete_and_no_mutation_to_real_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for d in ('config','data','inbox'):
                shutil.copytree(ROOT/d, root/d)
            data=root/'data/prospects.json'
            before=data.read_bytes()
            # Current date evaluated from the process clock, not frozen test time.
            from datetime import datetime,timezone
            now=datetime.now(timezone.utc).date().isoformat()
            candidate={'company':'Intake fixture only','url':'https://example.com/notice','identity_verified':True,'verified_trigger_date':now,'live_status_verified':True,
                       'gates':{g:'PASS' for g in POLICY['gates']}}
            (root/'inbox/candidates.json').write_text(json.dumps({'candidates':[candidate,{'company':'Russell Group'}]}))
            old=(engine.ROOT,engine.DATA,engine.INBOX)
            try:
                engine.ROOT,engine.DATA,engine.INBOX=root,root/'data',root/'inbox'
                result=engine.process()
            finally:
                engine.ROOT,engine.DATA,engine.INBOX=old
            self.assertEqual([r['decision'] for r in result],['HOLD','DUPLICATE'])
            self.assertEqual(json.loads(before),json.loads(data.read_bytes()))
            self.assertEqual(len(json.loads((root/'inbox/candidates.json').read_text())['candidates']),1)

if __name__=='__main__': unittest.main()
