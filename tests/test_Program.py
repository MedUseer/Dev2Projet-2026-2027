import unittest
from model.Grid import Grid
from model.Level import Level
from model.Robot import Robot
from model.Program import Program


class TestProgram(unittest.TestCase):
    """Tests unitaires pour les méthodes do_action(), run_step_by_step() et run_all() de la classe Program."""

    def setUp(self):
        """
        Prépare une grille 5x5 propre avant chaque test :
        - Robot au départ en (4, 0), orienté vers le haut ("up")
        - Gemme en (3, 0)
        - Mur en (2, 0)
        - Case d'arrivée en (3, 1)
        """
        self.grid = Grid(5, 5)
        self.grid.init_grid()
        self.grid.grid[3][0].type_cell = "gem"
        self.grid.grid[2][0].type_cell = "wall"
        self.grid.grid[3][1].type_cell = "arrival"

        self.level = Level()
        self.level.grid = self.grid.grid

        self.robot = Robot((4, 0), "up")
        self.prog = Program(self.robot, self.level)

    # =========================================================================
    # 1. Tests pour do_action()
    # =========================================================================

    def test_do_action_forward_valid(self):
        """Cas 1 : Avancer vers une case libre valide."""
        result = self.prog.do_action("forward")
        self.assertTrue(result)
        self.assertEqual(self.robot.current_position, (3, 0))
        self.assertEqual(self.level.grid[4][0].type_cell, "empty")
        self.assertEqual(self.level.grid[3][0].type_cell, "up")

    def test_do_action_forward_out_of_bounds(self):
        """Cas 2 : Avancer hors des limites de la grille (RM-01)."""
        self.robot.current_position = (0, 0)
        self.robot.direction = "up"
        result = self.prog.do_action("forward")
        self.assertFalse(result)
        self.assertEqual(self.robot.current_position, (0, 0))
        self.assertEqual(self.prog.error_message, "Out of the bounds !")
        self.assertEqual(self.prog.failed_step, 0)

    def test_do_action_forward_hit_wall(self):
        """Cas 3 : Avancer vers un mur (RM-06)."""
        self.robot.current_position = (3, 0)
        self.robot.direction = "up"  # (2, 0) est un mur
        result = self.prog.do_action("forward")
        self.assertFalse(result)
        self.assertEqual(self.robot.current_position, (3, 0))
        self.assertEqual(self.prog.error_message, "Hit a wall !")
        self.assertEqual(self.prog.failed_step, 0)

    def test_do_action_turn_left(self):
        """Cas 4 : Tourner à gauche sur place (EF-03.4)."""
        result = self.prog.do_action("turn_left")
        self.assertTrue(result)
        self.assertEqual(self.robot.direction, "left")
        self.assertEqual(self.robot.current_position, (4, 0))

    def test_do_action_turn_right(self):
        """Cas 5 : Tourner à droite sur place (EF-03.5)."""
        result = self.prog.do_action("turn_right")
        self.assertTrue(result)
        self.assertEqual(self.robot.direction, "right")
        self.assertEqual(self.robot.current_position, (4, 0))

    def test_do_action_collect_on_gem(self):
        """Cas 6 : Ramasser une gemme présente sur la case (RM-07)."""
        self.prog.do_action("forward")  # Déplace le robot sur la gemme en (3, 0)
        result = self.prog.do_action("collect")
        self.assertTrue(result)
        self.assertEqual(self.robot.collected_gems, 1)

        # En quittant la case (3, 0), celle-ci doit redevenir vide ("empty")
        self.prog.do_action("turn_right")
        self.prog.do_action("forward")
        self.assertEqual(self.level.grid[3][0].type_cell, "empty")

    def test_do_action_collect_on_empty(self):
        """Cas 7 : Appeler collect sur une case vide."""
        result = self.prog.do_action("collect")
        self.assertTrue(result)
        self.assertEqual(self.robot.collected_gems, 0)

    def test_do_action_invalid_values(self):
        """Cas 8 : Actions inconnues ou de mauvais type."""
        for invalid_action in ["jump", "", 123, None]:
            with self.subTest(action=invalid_action):
                result = self.prog.do_action(invalid_action)
                self.assertFalse(result)
                self.assertEqual(self.robot.current_position, (4, 0))
                self.assertEqual(self.prog.error_message, f"instructions failed : {invalid_action}")
                self.assertEqual(self.prog.failed_step, 0)

    # =========================================================================
    # 2. Tests pour run_step_by_step()
    # =========================================================================

    def test_run_step_by_step_simple_action(self):
        """Cas 1 : Exécution d'une instruction simple valide."""
        self.prog.instructions = ["forward", "turn_right"]
        result = self.prog.run_step_by_step()
        self.assertTrue(result)
        self.assertEqual(self.robot.current_position, (3, 0))
        self.assertEqual(self.prog.current_step, 1)

    def test_run_step_by_step_wall_collision(self):
        """Cas 2 : Collision avec un mur pendant le pas à pas (RM-06)."""
        self.prog.instructions = ["forward", "forward"]  # 2e forward tape le mur en (2, 0)
        self.assertTrue(self.prog.run_step_by_step())
        self.assertEqual(self.prog.current_step, 1)

        result = self.prog.run_step_by_step()
        self.assertFalse(result)
        self.assertEqual(self.prog.current_step, 1)
        self.assertEqual(self.prog.failed_step, 1)
        self.assertEqual(self.prog.error_message, "Hit a wall !")

    def test_run_step_by_step_repeat_block(self):
        """Cas 3 : Dépliage pas à pas d'un bloc répétition."""
        self.level.grid[2][0].type_cell = "empty"  # Libère le chemin
        self.prog.instructions = [[2, "forward"]]

        # 1er appel : 1 seul forward, current_step reste à 0
        self.assertTrue(self.prog.run_step_by_step())
        self.assertEqual(self.robot.current_position, (3, 0))
        self.assertEqual(self.prog.current_step, 0)

        # 2e appel : 2e forward, le bloc se termine et current_step passe à 1
        self.assertTrue(self.prog.run_step_by_step())
        self.assertEqual(self.robot.current_position, (2, 0))
        self.assertEqual(self.prog.current_step, 1)

    def test_run_step_by_step_if_else_block(self):
        """Cas 4 : Exécution d'un bloc conditionnel si / sinon."""
        self.prog.instructions = [
            "forward",                                 # Va en (3, 0), mur devant en (2, 0)
            ["wall", ["turn_right"], ["turn_left"]],   # Mur devant -> branche if (turn_right)
            ["wall", ["turn_left"], ["forward"]],      # Plus de mur devant -> branche else (forward vers (3, 1))
        ]
        self.assertTrue(self.prog.run_step_by_step())
        self.assertTrue(self.prog.run_step_by_step())
        self.assertEqual(self.robot.direction, "right")
        self.assertEqual(self.prog.current_step, 2)

        self.assertTrue(self.prog.run_step_by_step())
        self.assertEqual(self.robot.current_position, (3, 1))
        self.assertTrue(self.prog.reached())

    def test_run_step_by_step_invalid_block(self):
        """Cas 5 : Bloc invalide (trop court ou mauvais en-tête)."""
        for bad_block in [["wall"], [1.5, "forward"]]:
            with self.subTest(block=bad_block):
                self.prog.current_step = 0
                self.prog.instructions = [bad_block]
                result = self.prog.run_step_by_step()
                self.assertFalse(result)
                self.assertEqual(self.prog.current_step, 0)
                self.assertEqual(self.prog.failed_step, 0)
                self.assertIn("Invalid block", self.prog.error_message)

    def test_run_step_by_step_empty_block(self):
        """Cas 6 : Bloc produisant 0 action (répétition 0 fois ou condition fausse sans else)."""
        self.prog.instructions = [[0, "forward"], ["wall", "turn_left"]]

        self.assertTrue(self.prog.run_step_by_step())
        self.assertEqual(self.robot.current_position, (4, 0))
        self.assertEqual(self.prog.current_step, 1)

        self.assertTrue(self.prog.run_step_by_step())
        self.assertEqual(self.robot.direction, "up")
        self.assertEqual(self.prog.current_step, 2)

    def test_run_step_by_step_already_at_arrival(self):
        """Cas 7 : Robot déjà sur la case d'arrivée (RM-08)."""
        self.prog.instructions = ["forward", "turn_right", "forward", "forward"]
        self.assertTrue(self.prog.run_step_by_step())  # (3, 0)
        self.assertTrue(self.prog.run_step_by_step())  # right
        self.assertTrue(self.prog.run_step_by_step())  # (3, 1) arrival
        self.assertTrue(self.prog.reached())

        # Un appel supplémentaire doit retourner False sans bouger le robot
        self.assertFalse(self.prog.run_step_by_step())
        self.assertEqual(self.robot.current_position, (3, 1))

    def test_run_step_by_step_out_of_range_and_empty(self):
        """Cas 8 : current_step négatif, hors limite ou liste vide."""
        # Liste vide
        self.prog.instructions = []
        self.assertFalse(self.prog.run_step_by_step())

        # current_step négatif
        self.prog.instructions = ["forward"]
        self.prog.current_step = -1
        self.assertFalse(self.prog.run_step_by_step())

        # current_step >= len(instructions)
        self.prog.current_step = 1
        self.assertFalse(self.prog.run_step_by_step())

    def test_run_step_by_step_invalid_current_step_type(self):
        """Cas 9 : current_step n'est pas un entier valide (str, float, None, bool)."""
        self.prog.instructions = ["forward"]
        for bad_step in ["0", 1.5, None, True]:
            with self.subTest(current_step=bad_step):
                self.prog.current_step = bad_step
                with self.assertRaises(TypeError):
                    self.prog.run_step_by_step()

    def test_run_step_by_step_none_robot_or_level(self):
        """Cas 10 : robot ou level vaut None."""
        prog_no_robot = Program(None, self.level)
        prog_no_robot.instructions = ["forward"]
        with self.assertRaises(TypeError):
            prog_no_robot.run_step_by_step()

        prog_no_level = Program(self.robot, None)
        prog_no_level.instructions = ["forward"]
        with self.assertRaises(TypeError):
            prog_no_level.run_step_by_step()

    # =========================================================================
    # 3. Tests pour run_all()
    # =========================================================================

    def test_run_all_valid_sequence(self):
        """Cas 1 : Exécution complète d'une séquence valide (simples + blocs)."""
        self.prog.instructions = [
            "forward",
            "collect",
            ["wall", ["turn_right"], ["turn_left"]],
            "forward",
        ]
        result = self.prog.run_all()
        self.assertTrue(result)
        self.assertEqual(self.robot.current_position, (3, 1))
        self.assertEqual(self.robot.collected_gems, 1)
        self.assertTrue(self.prog.reached())

    def test_run_all_stops_immediately_on_arrival(self):
        """Cas 2 : Arrêt immédiat dès l'arrivée, même s'il reste des instructions (RM-08)."""
        self.prog.instructions = [
            "forward",
            "turn_right",
            "forward",      # Atteint l'arrivée en (3, 1)
            [5, "forward"], # Ne doit pas être exécuté (sinon sortie de grille)
        ]
        result = self.prog.run_all()
        self.assertTrue(result)
        self.assertEqual(self.robot.current_position, (3, 1))
        self.assertTrue(self.prog.reached())

    def test_run_all_stops_on_wall(self):
        """Cas 3 : Arrêt immédiat lors d'une collision avec un mur (RM-06)."""
        self.prog.instructions = ["forward", "forward", "turn_right"]
        result = self.prog.run_all()
        self.assertFalse(result)
        self.assertEqual(self.robot.current_position, (3, 0))
        self.assertEqual(self.prog.failed_step, 1)
        self.assertEqual(self.prog.error_message, "Hit a wall !")

    def test_run_all_stops_on_out_of_bounds(self):
        """Cas 4 : Arrêt immédiat lors d'une sortie de grille (RM-01)."""
        self.prog.instructions = ["turn_left", "forward"]  # Vers la gauche depuis (4, 0) -> col = -1
        result = self.prog.run_all()
        self.assertFalse(result)
        self.assertEqual(self.robot.current_position, (4, 0))
        self.assertEqual(self.prog.failed_step, 1)
        self.assertEqual(self.prog.error_message, "Out of the bounds !")

    def test_run_all_empty_instructions(self):
        """Cas 5 : Liste d'instructions vide."""
        self.prog.instructions = []
        result = self.prog.run_all()
        self.assertFalse(result)
        self.assertEqual(self.robot.current_position, (4, 0))
        self.assertEqual(self.prog.current_step, 0)

    def test_run_all_none_robot_or_level(self):
        """Cas 6 : robot ou level vaut None."""
        prog_no_robot = Program(None, self.level)
        prog_no_robot.instructions = ["forward"]
        with self.assertRaises(TypeError):
            prog_no_robot.run_all()

        prog_no_level = Program(self.robot, None)
        prog_no_level.instructions = ["forward"]
        with self.assertRaises(TypeError):
            prog_no_level.run_all()


if __name__ == "__main__":
    unittest.main()