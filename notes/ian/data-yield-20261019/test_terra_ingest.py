"""Regression cases found while reviewing actual public source responses."""
import unittest
import terra_ingest as t

class StagingChecks(unittest.TestCase):
    def gc(self,id=1,name='Example Cave',**fields):
        return t.parse_grottocenter({'id':id,'name':name,'latitude':'41.5','longitude':'-121.5','precision':None,'isSensitive':False,**fields},str(id)+'.json')[0]
    def test_original_coordinate_and_unknown_accuracy(self):
        m=self.gc();self.assertEqual(m['coordinate']['original']['latitude'],'41.5');self.assertIsNone(m['coordinate']['accuracy_m'])
    def test_invalid_coordinates_never_become_points(self):
        for lat in [True,'NaN',91,'inf',None]:self.assertIsNone(self.gc(latitude=lat)['coordinate'])
    def test_nearby_equal_names_are_not_identity(self):
        self.assertEqual(len(t.build([self.gc(1),self.gc(2)])['candidates']),2)
    def test_same_source_id_retains_both_provenances(self):
        a=self.gc();b=self.gc();b['mention_id']='another-file#1'
        c=t.build([a,b])['candidates'];self.assertEqual(len(c),1);self.assertEqual(len(c[0]['mention_ids']),2)
    def test_source_distinct_caves_cannot_merge_through_review_bridge(self):
        a=self.gc(1,cave={'id':5});b=self.gc(2,cave={'id':6});a['review_key']=b['review_key']='example'
        self.assertEqual(len(t.build([a,b])['candidates']),2)
    def test_sensitive_link_cannot_leak_through_public_alias(self):
        a=self.gc();b=self.gc(isSensitive=True);b['mention_id']='sensitive-alias#1'
        d=t.build([a,b]);self.assertFalse(d['candidates'][0]['coordinate_claims']);self.assertTrue(all(m['coordinate'] is None for m in d['mentions']))
    def test_deleted_or_redirected_record_is_not_active_location(self):
        for fields in [{'isDeleted':True},{'redirectTo':88},{'isSensitiveLocked':True}]:self.assertIsNone(self.gc(**fields)['coordinate'])
    def test_closed_access_is_a_field_not_location_redaction(self):
        m=t.parse_overpass({'elements':[{'id':1,'type':'node','lat':41,'lon':-121,'tags':{'name':'Example','access':'no'}}]},'sample')[0]
        self.assertIsNotNone(m['coordinate']);self.assertIn('access=no',m['access_evidence'])
    def test_unlocated_historical_record_stays_searchable_without_pin(self):
        m=t.parse_manual({'mentions':[{'name':'Example','source_url':'https://example.org/report','document_reuse_status':'not_cleared','record_facts_license':'facts_paraphrased'}]},'sample')
        c=t.build(m)['candidates'][0];self.assertIsNone(c['geometry']);self.assertEqual(c['full_document_reuse'],['not_cleared']);self.assertEqual(c['record_licenses'],['facts_paraphrased'])
    def test_explicit_review_links_unlocated_provenance(self):
        m=t.parse_manual({'mentions':[{'name':'Example','review_key':'same'},{'name':'Historical alias','review_key':'same'}]},'sample')
        c=t.build(m)['candidates'];self.assertEqual(len(c),1);self.assertEqual(len(c[0]['mention_ids']),2);self.assertFalse(c[0]['publication_approved'])
    def test_derived_point_requires_original_controls_and_derivation(self):
        c={'lat':41.5,'lon':-121.5,'derived_from_source':True}
        r={'name':'Example','coordinate':c}
        self.assertIsNone(t.parse_manual({'mentions':[r]},'sample')[0]['coordinate'])
        c.update(original={'pdf_xy':[20,30]},derivation='Embedded map controls',method='digitized symbol')
        point=t.parse_manual({'mentions':[r]},'sample')[0]['coordinate']
        self.assertIsNone(point['accuracy_m']);self.assertEqual(point['original'],{'pdf_xy':[20,30]})

if __name__=='__main__':unittest.main()
