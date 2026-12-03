from multiprocessing.managers import BaseManager
from queue import Queue

ADDRESS = ("127.0.0.1", 50000)
AUTHKEY = b"tp2-local"

task_queue = Queue()
result_queue = Queue()


class QueueManager(BaseManager):
    pass


class QueueClient(BaseManager):
    pass


QueueManager.register("get_task_queue", callable=lambda: task_queue)
QueueManager.register("get_result_queue", callable=lambda: result_queue)

QueueClient.register("get_task_queue")
QueueClient.register("get_result_queue")


def main():
    manager = QueueManager(address=ADDRESS, authkey=AUTHKEY)
    server = manager.get_server()
    print(f"Gestionnaire prêt sur {ADDRESS[0]}:{ADDRESS[1]}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
