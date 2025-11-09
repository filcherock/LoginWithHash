from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=True)
    password = Column(String, nullable=True)

    def __repl__(self):
        return f"<User(id={self.id}, name={self.name}, password={self.password})>"

class DataBase:
    def __init__(self) -> None:
        self.engine = create_engine('sqlite:///users.db')
        Base.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()
    
    def register(self,  name, password):
        user = User(name=name, password=password)
        self.session.add(user)
        self.session.commit()

    def login(self, name, password):
        user = self.session.query(User).filter_by(name=name, password=password).first()
        if user:
            return True
        else:
            return False

    def get_all_users(self):
        users = self.session.query(User).all()
        return [user.repl() for user in users]