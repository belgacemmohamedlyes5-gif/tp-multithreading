import unittest

from numpy.testing import assert_allclose

from tp_multithreading.task import Task


class TestTask(unittest.TestCase):
    def test_work_solves_linear_system(self):
        task = Task(size=10)
        task.work()
        assert_allclose(task.a @ task.x, task.b)
