from numpy.testing import assert_allclose

from tp_multithreading.manager import ADDRESS, AUTHKEY, QueueClient
from tp_multithreading.task import Task


class Boss:
    def __init__(self, client: QueueClient):
        self.task_queue = client.get_task_queue()
        self.result_queue = client.get_result_queue()

    def run(self, task_count: int = 10, worker_count: int = 2):
        pending = {
            identifier: Task(identifier=identifier, size=500)
            for identifier in range(1, task_count + 1)
        }
        try:
            for task in pending.values():
                self.task_queue.put(task)

            for _ in range(task_count):
                result = self.result_queue.get(timeout=120)
                task = pending.pop(result.identifier)
                assert_allclose(task.a @ result.x, task.b, atol=1e-10)
                print(f"Tâche {task.identifier} vérifiée en {result.time:.4f} s.")
        finally:
            for _ in range(worker_count):
                self.task_queue.put(None)

        print(f"{task_count} tâches vérifiées.")


def main():
    client = QueueClient(address=ADDRESS, authkey=AUTHKEY)
    client.connect()
    Boss(client).run()


if __name__ == "__main__":
    main()
