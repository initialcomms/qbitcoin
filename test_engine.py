import unittest,hashlib
from engine import Energy,Scheduler
class Tests(unittest.TestCase):
 def setUp(self):
  self.t=100;self.s=Scheduler(':memory:',lambda:self.t);self.s.heartbeat('a',4,8,10);self.s.heartbeat('b',24,32,100)
 def job(self):return self.s.submit('abc',gpu=12,approved=True)
 def test_energy(self):self.assertAlmostEqual(Energy(5000,8,.2,.18,0,5,.06,.9,8).evaluate()['net'],8/3)
 def test_solar(self):self.assertAlmostEqual(Energy(1000,1,.3,.18,1,0,.06,.9,0).evaluate()['net'],-.18)
 def test_invalid(self):
  with self.assertRaises(ValueError):Energy(1,1,.2,.1,0,0,.1,0,0).evaluate()
 def test_privacy(self):
  with self.assertRaises(PermissionError):self.s.submit('private',classification='private',approved=True)
 def test_match(self):self.job();self.assertIsNone(self.s.claim('a'));self.assertIsNotNone(self.s.claim('b'))
 def test_disabled(self):self.job();self.s.heartbeat('b',24,32,100,False);self.assertIsNone(self.s.claim('b'))
 def test_retry(self):
  self.job();j=self.s.claim('b',10);self.t+=11;self.s.heartbeat('c',24,32,100);k=self.s.claim('c');self.assertEqual(j['id'],k['id']);self.assertNotEqual(j['token'],k['token'])
  with self.assertRaises(ValueError):self.s.complete('b',j['id'],j['token'],'bad')
 def test_verify_reward(self):
  self.job();j=self.s.claim('b');h=hashlib.sha256(b'abc').hexdigest()
  with self.assertRaises(ValueError):self.s.complete('b',j['id'],j['token'],'bad')
  self.s.complete('b',j['id'],j['token'],h);self.assertEqual(self.s.balances(),{'b':1})
  with self.assertRaises(ValueError):self.s.complete('b',j['id'],j['token'],h)
if __name__=='__main__':unittest.main()
