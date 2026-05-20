from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Text

Base = declarative_base()

class StudentQuery(Base):

    __tablename__ = "student_queries"

    id = Column(Integer, primary_key=True)

    subject_name = Column(String(120))
    topic_name = Column(String(120))

    student_question = Column(Text)
    generated_response = Column(Text)

class LearningRecommendation(Base):

    __tablename__ = "learning_recommendations"

    id = Column(Integer, primary_key=True)

    recommendation_type = Column(String(120))
    recommendation = Column(Text)
