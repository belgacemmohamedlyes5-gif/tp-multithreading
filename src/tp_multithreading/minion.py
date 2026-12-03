from tp_multithreading.manager import ADDRESS, AUTHKEY, QueueClient


class Minion:
    def __init__(self, client: QueueClient):
        self.task_queue = client.get_task_queue()
        self.result_queue = client.get_result_queue()

    def run(self):
        print("Minion prêt, en attente de tâches.", flush=True)
        while True:
            task = self.task_queue.get()
            if task is None:
                return

            task.work()
            self.result_queue.put(task)
            print(f"Tâche {task.identifier} terminée.", flush=True)


def main():
    client = QueueClient(address=ADDRESS, authkey=AUTHKEY)
    client.connect()
    Minion(client).run()


if __name__ == "__main__":
    main()
