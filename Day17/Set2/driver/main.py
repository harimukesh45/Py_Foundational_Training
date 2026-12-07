import threading

from src.transfer_queue import (
    producer,
    worker,
    transfer_requests
)

from src.transfer_procedure import TransferProcedure

from src.transfer_service import TransferService

from src.race_condition import BankAccount

from src.gil_demo import (
    io_task,
    cpu_task,
    run_sequential,
    run_thread_pool,
    run_process_pool
)






def main():

    # Test Case 1: Without Lock

    print("----- WITHOUT LOCK -----")

    account = BankAccount(1000)

    t1 = threading.Thread(
        target=account.withdraw_without_lock,
        args=(200,),
        name="Thread-1"
    )

    t2 = threading.Thread(
        target=account.withdraw_without_lock,
        args=(300,),
        name="Thread-2"
    )

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Expected balance: 500")
    print("Actual balance:", account.balance)


    # Test Case 2: With Lock

    print("\n----- WITH LOCK -----")

    account = BankAccount(1000)

    t1 = threading.Thread(
        target=account.withdraw_with_lock,
        args=(200,),
        name="Thread-1"
    )

    t2 = threading.Thread(
        target=account.withdraw_with_lock,
        args=(300,),
        name="Thread-2"
    )

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Expected balance: 500")
    print("Actual balance:", account.balance)

    assert account.balance == 500

    print("Balance verified successfully!")

    io_values = [1, 2, 3, 4]

    cpu_values = [
        5000000,
        5000000,
        5000000,
        5000000
    ]

    # I/O-bound experiment

    print("----- I/O BOUND TASK -----")

    io_seq = run_sequential(io_task, io_values)

    io_thread = run_thread_pool(io_task, io_values)

    io_process = run_process_pool(io_task, io_values)

    print(f"Sequential: {io_seq:.2f} seconds")
    print(f"ThreadPool: {io_thread:.2f} seconds")
    print(f"ProcessPool: {io_process:.2f} seconds")


    # CPU-bound experiment

    print("\n----- CPU BOUND TASK -----")

    cpu_seq = run_sequential(cpu_task, cpu_values)

    cpu_thread = run_thread_pool(cpu_task, cpu_values)

    cpu_process = run_process_pool(cpu_task, cpu_values)

    print(f"Sequential: {cpu_seq:.2f} seconds")
    print(f"ThreadPool: {cpu_thread:.2f} seconds")
    print(f"ProcessPool: {cpu_process:.2f} seconds")

    service = TransferProcedure()

    print("----- INITIAL BALANCE -----")

    service.show_accounts()


    # Test Case 1
    print("\n----- SUCCESSFUL TRANSFER -----")

    result = service.transfer(101, 102, 2000)

    print(result)

    service.show_accounts()


    # Test Case 2
    print("\n----- INSUFFICIENT BALANCE -----")

    result = service.transfer(101, 102, 50000)

    print(result)

    service.show_accounts()


    # Test Case 3
    print("\n----- INVALID RECEIVER -----")

    result = service.transfer(101, 999, 1000)

    print(result)

    service.show_accounts()


    # Test Case 4
    print("\n----- INVALID AMOUNT -----")

    result = service.transfer(101, 102, -500)

    print(result)

    service.show_accounts()
    # Timing comparison

    print("\n----- TIMING COMPARISON -----")

    print(f"{'Method':<15}{'I/O Task':<15}{'CPU Task':<15}")

    print(f"{'Sequential':<15}{io_seq:<15.2f}{cpu_seq:<15.2f}")

    print(f"{'ThreadPool':<15}{io_thread:<15.2f}{cpu_thread:<15.2f}")

    print(f"{'ProcessPool':<15}{io_process:<15.2f}{cpu_process:<15.2f}")


    
    service = TransferService()

    print("----- INITIAL BALANCE -----")

    service.show_accounts()


    # Test Case 1: Successful transfer

    print("\n----- SUCCESSFUL TRANSFER -----")

    service.transfer(101, 102, 2000)

    service.show_accounts()


    # Test Case 2: Insufficient balance

    print("\n----- INSUFFICIENT BALANCE -----")

    service.transfer(101, 102, 50000)

    service.show_accounts()


    # Test Case 3: Invalid receiver

    print("\n----- INVALID RECEIVER -----")

    service.transfer(101, 999, 1000)

    service.show_accounts()

    service = TransferProcedure()

    print("----- INITIAL BALANCE -----")

    service.show_accounts()


    # Test Case 1
    print("\n----- SUCCESSFUL TRANSFER -----")

    result = service.transfer(101, 102, 2000)

    print(result)

    service.show_accounts()


    # Test Case 2
    print("\n----- INSUFFICIENT BALANCE -----")

    result = service.transfer(101, 102, 50000)

    print(result)

    service.show_accounts()


    # Test Case 3
    print("\n----- INVALID RECEIVER -----")

    result = service.transfer(101, 999, 1000)

    print(result)

    service.show_accounts()


    # Test Case 4
    print("\n----- INVALID AMOUNT -----")

    result = service.transfer(101, 102, -500)

    print(result)

    service.show_accounts()

    service = TransferProcedure()

    print("----- INITIAL BALANCES -----")

    service.show_accounts()


    # Create worker thread
    worker_thread = threading.Thread(
        target=worker
    )

    worker_thread.start()


    # Create producer threads
    t1 = threading.Thread(
        target=producer,
        args=(101, 102, 1000)
    )

    t2 = threading.Thread(
        target=producer,
        args=(102, 103, 500)
    )

    t3 = threading.Thread(
        target=producer,
        args=(103, 101, 2000)
    )

    t4 = threading.Thread(
        target=producer,
        args=(101, 102, 50000)
    )

    t5 = threading.Thread(
        target=producer,
        args=(101, 999, 1000)
    )


    # Start producer threads
    threads = [t1, t2, t3, t4, t5]

    for t in threads:
        t.start()


    # Wait for all producers
    for t in threads:
        t.join()


    # Wait for all transfer requests
    class transfer_requests:
        ...

    transfer_requests.join()


    # Send stop signal
    transfer_requests.put(None)


    # Wait for worker to stop
    worker_thread.join()


    print("\n----- FINAL BALANCES -----")

    service.show_accounts()

if __name__ == "__main__":
    main()