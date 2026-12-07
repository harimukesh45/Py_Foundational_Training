from pymongo.errors import ConnectionFailure
from src.mongo_connection import get_connection
from src.retry import retry

class FeedbackRepository:
    def __init__(self):
        self.client = get_connection()
        self.collection = self.client['LearningDB']['feedback']

    def add_feedback(self, learner_id, name, rating, comment):
        return self.collection.insert_one(dict(learner_id=learner_id, name=name, rating=rating, comment=comment)).inserted_id

    def get_all_feedback(self):
        return retry(lambda: list(self.collection.find({}, {'_id': 0})), ConnectionFailure, 'Feedback read')

    def get_feedback_by_learner(self, learner_id):
        return retry(lambda: list(self.collection.find({'learner_id': learner_id}, {'_id': 0})), ConnectionFailure, 'Feedback read')

    def get_high_ratings(self):
        return list(self.collection.find({'rating': {'$gte': 4}}, {'_id': 0, 'name': 1, 'rating': 1}))

    def update_feedback(self, feedback_id, rating, comment):
        return self.collection.update_one({'_id': feedback_id}, {'$set': {'rating': rating, 'comment': comment}}).modified_count

    def delete_feedback(self, feedback_id):
        return self.collection.delete_one({'_id': feedback_id}).deleted_count

    def close(self):
        self.client.close()
