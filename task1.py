from queue import Queue
import time
import itertools

REQUEST_PROCESSING_TIME = 0.5


class ServiceCenter:
    """Service center that handles requests using a queue."""

    def __init__(self) -> None:
        self.queue: Queue = Queue()
        self._id_generator = itertools.count(1)

    def generate_request(self) -> dict:
        """Generate a new request and add it to the queue."""
        request_id = next(self._id_generator)
        request = {"id": request_id, "data": f"Request #{request_id}"}
        self.queue.put(request)
        print(f"Request added to queue: {request}")
        return request

    def process_request(self) -> None:
        """Process the next request in the queue if available."""
        if not self.queue.empty():
            request = self.queue.get()
            print(f"Processing request: {request}")
            time.sleep(REQUEST_PROCESSING_TIME)
            print(f"Request processed: {request}")
        else:
            print("The queue is empty, no requests to process.")


def main() -> None:
    service_center = ServiceCenter()

    while True:
        print("\nMenu:")
        print("1 — generate request")
        print("2 — process request")
        print("3 — exit")

        choice = input("Your choice: ").strip()

        if choice == "1":
            service_center.generate_request()
        elif choice == "2":
            service_center.process_request()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
