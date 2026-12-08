import unittest

from pyjosa.exceptions import JosaTypeException, NotHangleException
from pyjosa.josa import Josa


class JosaCompatibilityTest(unittest.TestCase):
    def test_instance_methods_accept_keyword_arguments(self):
        josa = Josa()

        self.assertEqual(josa.get_josa(string='사과', josa='은'), '는')
        self.assertEqual(josa.get_full_string(string='사과', josa='은'), '사과는')

    def test_subject_and_name_particles_keep_their_meanings(self):
        self.assertEqual(Josa.get_josa(string='수빈', josa='가'), '이')
        self.assertEqual(Josa.get_josa(string='수빈', josa='이가'), '이가')

    def test_directional_particle_keeps_legacy_selection(self):
        self.assertEqual(Josa.get_full_string(string='서울', josa='로'), '서울으로')

    def test_invalid_particle_raises_josa_type_exception(self):
        with self.assertRaises(JosaTypeException):
            Josa.get_josa(string='사과', josa='과일')

    def test_non_hangul_suffix_raises_not_hangle_exception(self):
        with self.assertRaises(NotHangleException):
            Josa.get_full_string(string='pyjosa', josa='는')
