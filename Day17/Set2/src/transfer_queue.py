import threading
from queue import Queue
from src.transfer_procedure import TransferProcedure


# Create a shared queue
transfer_requests = Queue()


# Producer function
def producer(from_id, to_id, amount):

    request = (from_id, to_id, amount)

    transfer_requests.put(request)

    print(
        f"Request added: {from_id} -> {to_id}, "
        f"Amount: {amount}"
    )


# Consumer / Worker function
def worker():

    service = TransferProcedure()

    while True:

        request = transfer_requests.get()

        try:

            # Stop the worker
            if request is None:
                print("Worker stopped")
                break

            from_id, to_id, amount = request

            print(
                f"Processing: {from_id} -> {to_id}, "
                f"Amount: {amount}"
            )

            result = service.transfer(
                from_id,
                to_id,
                amount
            )

            print(result)

        except Exception as e:

            print(f"Worker error: {e}")

        finally:

            transfer_requests.task_done()