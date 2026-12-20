import unittest
from model.Level import Level
from model.LevelResult import LevelResult


class TestCalculateStars(unittest.TestCase):
    """Tests unitaires de LevelResult.calculate_stars()."""

    def setUp(self):
        """Niveau avec reference_solution_instructions_count = 5 et max_instructions = 10."""
        self.level = Level("Niveau test", [[]], ["a"], 10, 5)

    def stars_for(self, instructions_count):
        result = LevelResult("Niveau test", True, instructions_count)
        return result.calculate_stars(self.level)

    def test_same_as_reference(self):
        """Cas 1 : aussi court que la formatrice -> 3 étoiles."""
        self.assertEqual(self.stars_for(5), 3)

    def test_shorter_than_reference(self):
        """Cas 2 et 3 : plus court que la formatrice (et borne minimale) -> 3 étoiles."""
        self.assertEqual(self.stars_for(4), 3)
        self.assertEqual(self.stars_for(1), 3)

    def test_one_or_two_more(self):
        """Cas 4 et 5 : 1 ou 2 instructions de plus -> 2 étoiles."""
        self.assertEqual(self.stars_for(6), 2)
        self.assertEqual(self.stars_for(7), 2)

    def test_more_than_two_more(self):
        """Cas 6 et 7 : 3 instructions de plus (et borne maximale) -> 1 étoile."""
        self.assertEqual(self.stars_for(8), 1)
        self.assertEqual(self.stars_for(10), 1)

    def test_out_of_bounds(self):
        """Cas 8, 9 et 10 : programme vide, négatif ou au-dessus du maximum -> ValueError."""
        for count in (0, -2, 11):
            with self.assertRaises(ValueError):
                self.stars_for(count)

    def test_wrong_type_count(self):
        """Cas 11 et 12 : instructions_count n'est pas un entier -> TypeError."""
        for count in ("5", 5.0):
            with self.assertRaises(TypeError):
                self.stars_for(count)

    def test_level_not_completed(self):
        """Cas 13 : le niveau n'est pas réussi -> ValueError."""
        result = LevelResult("Niveau test", False, 5)
        with self.assertRaises(ValueError):
            result.calculate_stars(self.level)

    def test_level_none(self):
        """Cas 14 : level vaut None -> TypeError."""
        result = LevelResult("Niveau test", True, 5)
        with self.assertRaises(TypeError):
            result.calculate_stars(None)

    def test_stars_count_updated_and_level_unchanged(self):
        """Cas 15 : stars_count prend la valeur retournée et le niveau n'est pas modifié."""
        result = LevelResult("Niveau test", True, 6)
        stars = result.calculate_stars(self.level)
        self.assertEqual(result.stars_count, stars)
        self.assertEqual(result.stars_count, 2)
        self.assertEqual(self.level.reference_solution_instructions_count, 5)
        self.assertEqual(self.level.max_instructions, 10)


class TestIsBetterThan(unittest.TestCase):
    """Tests unitaires de LevelResult.is_better_than()."""

    def result(self, stars, instructions_count):
        return LevelResult("Niveau test", True, instructions_count, stars)

    def test_more_stars(self):
        """Cas 1 : plus d'étoiles -> meilleur, même avec plus d'instructions."""
        self.assertTrue(self.result(3, 6).is_better_than(self.result(2, 4)))

    def test_less_stars(self):
        """Cas 2 : moins d'étoiles -> pas meilleur, même avec moins d'instructions."""
        self.assertFalse(self.result(1, 3).is_better_than(self.result(2, 9)))

    def test_same_stars_fewer_instructions(self):
        """Cas 3 : mêmes étoiles et moins d'instructions -> meilleur."""
        self.assertTrue(self.result(3, 4).is_better_than(self.result(3, 5)))

    def test_same_stars_same_instructions(self):
        """Cas 4 : résultat identique -> pas meilleur (on garde l'ancien)."""
        self.assertFalse(self.result(2, 6).is_better_than(self.result(2, 6)))

    def test_same_stars_more_instructions(self):
        """Cas 5 : mêmes étoiles et plus d'instructions -> pas meilleur."""
        self.assertFalse(self.result(2, 7).is_better_than(self.result(2, 6)))

    def test_objects_unchanged(self):
        """Cas 6 : les deux résultats comparés ne sont pas modifiés."""
        new, old = self.result(3, 4), self.result(2, 6)
        new.is_better_than(old)
        self.assertEqual(new.to_dict(), {"title": "Niveau test", "completed": True, "instructions_count": 4, "stars_count": 3})
        self.assertEqual(old.to_dict(), {"title": "Niveau test", "completed": True, "instructions_count": 6, "stars_count": 2})

    def test_other_none(self):
        """Cas 7 : other vaut None -> AttributeError (PRE non respectée)."""
        with self.assertRaises(AttributeError):
            self.result(3, 4).is_better_than(None)


class TestFromDict(unittest.TestCase):
    """Tests unitaires de LevelResult.from_dict() (lecture de player_record.json, D-02)."""

    def setUp(self):
        self.data = {"title": "Niveau test", "completed": True, "instructions_count": 6, "stars_count": 2}

    def test_valid_dict(self):
        """Cas 1 : dictionnaire complet -> objet LevelResult avec les mêmes valeurs."""
        result = LevelResult.from_dict(self.data)
        self.assertIsInstance(result, LevelResult)
        self.assertEqual(result.title, "Niveau test")
        self.assertTrue(result.completed)
        self.assertEqual(result.instructions_count, 6)
        self.assertEqual(result.stars_count, 2)

    def test_round_trip(self):
        """Cas 2 : from_dict(to_dict()) redonne le même résultat."""
        original = LevelResult("Niveau 2", True, 4, 3)
        copy = LevelResult.from_dict(original.to_dict())
        self.assertEqual(copy.to_dict(), original.to_dict())

    def test_dict_unchanged(self):
        """Cas 3 : le dictionnaire donné n'est pas modifié."""
        before = dict(self.data)
        LevelResult.from_dict(self.data)
        self.assertEqual(self.data, before)

    def test_extra_key_ignored(self):
        """Cas 4 : une clé en plus est ignorée."""
        self.data["date"] = "20/12/2026"
        result = LevelResult.from_dict(self.data)
        self.assertEqual(result.stars_count, 2)

    def test_missing_key(self):
        """Cas 5 : une clé manquante -> KeyError."""
        del self.data["stars_count"]
        with self.assertRaises(KeyError):
            LevelResult.from_dict(self.data)

    def test_none(self):
        """Cas 6 : data vaut None -> TypeError."""
        with self.assertRaises(TypeError):
            LevelResult.from_dict(None)


if __name__ == "__main__":
    unittest.main()