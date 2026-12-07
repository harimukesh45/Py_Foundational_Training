from uuid import uuid4
from pymongo.errors import PyMongoError, ConnectionFailure
import pyodbc
from src.feedback_repository import FeedbackRepository
from src.learner_service import LearnerService
from src.activity_repository import ActivityRepository
from src.concurrent_feedback import compare_loading
from src.retry import retry, DatabaseConnectionError


def main():
    repo = None
    try:
        repo = FeedbackRepository()
        print('\n--- Task 1: CRUD ---')
        id1 = repo.add_feedback(101, 'Arun', 5, 'Excellent')
        id2 = repo.add_feedback(102, 'Kumar', 3, 'Average')
        print(repo.get_feedback_by_learner(101))
        print(repo.get_high_ratings())
        print('Updated:', repo.update_feedback(id2, 4, 'Good'))
        print('Deleted:', repo.delete_feedback(id2))
        print('\n--- Task 2: Combined data ---')
        try:
            print(LearnerService(repo).get_learner_details(101))
        except (DatabaseConnectionError, pyodbc.Error):
            print('SQL Server unavailable or query failed. Check SQL setup and password.')
        print('\n--- Task 3: Indexes ---')
        activity = ActivityRepository(repo.client)
        activity.create_indexes()
        key = str(uuid4())
        print(activity.add_activity(key, 101, 'LOGIN'))
        print(activity.add_activity(key, 101, 'LOGIN'))
        print(activity.collection.index_information())
        print('\n--- Task 4: Concurrent reads ---')
        for i in range(101, 151):
            repo.collection.update_one({'demo_key': f'benchmark-{i}'}, {'$setOnInsert': {'learner_id': i, 'name': f'Learner {i}', 'rating': 4, 'comment': 'Practice feedback'}}, upsert=True)
        compare_loading(repo)
        print('\n--- Task 5: Simulated connection failure ---')
        def fail():
            raise ConnectionFailure('Simulated timeout')
        try:
            retry(fail, ConnectionFailure, 'Demo connection')
        except DatabaseConnectionError as e:
            print(e)
    except DatabaseConnectionError as e:
        print(e)
    except (PyMongoError, pyodbc.Error):
        print('Database operation failed. Check server and database setup.')
    finally:
        if repo is not None:
            repo.close()

if __name__ == '__main__':
    main()
