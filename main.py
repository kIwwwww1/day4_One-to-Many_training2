from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, Session, relationship

engine = create_engine('postgresql://postgres:12345@localhost:5432/postgres')
Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    birth_year = Column(Integer)

    books = relationship('Book', back_populates='author', cascade='all, delete-orphan')


class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True)
    title = Column(String)
    published_year = Column(Integer)

    author_id = Column(Integer, ForeignKey('authors.id'))
    author = relationship('Author', back_populates='books')

Base.metadata.create_all(engine)

def create_authots():
    with Session(engine) as session:
        authors = [
            Author(name='Джоан Роулинг', birth_year=1965),
            Author(name='Джордж Оруэлл', birth_year=1903),
            Author(name='Лев Толстой', birth_year=1903),
            Author(name='Александр Пушкин', birth_year=1903),
        ]
        session.add_all(authors)
        session.commit()
        print('Авторы добавлены')
    
def create_books():
    with Session(engine) as session:
        books = [
            Book(title='Гарри Поттер и философский камень', published_year=1997, author_id=1),
            Book(title='Война и мир', published_year=1869, author_id=3),
            Book(title='Воскресение', published_year=1899, author_id=3),
            Book(title='Евгений Онегин', published_year=1833, author_id=4),
            Book(title='Скотный двор', published_year=1945, author_id=2),
            Book(title='Гарри Поттер и узник Азкабана', published_year=1999, author_id=1)

        ]
        session.add_all(books)
        session.commit()
        print('Книги добавлены')


def get_book_for_authoe():
    aut_id = int(input('Введите id автора: '))
    with Session(engine) as session:
        try:
            author = session.query(Author).filter_by(id=aut_id).first()
            for book in author.books:
                print(f'{book.author.name} == {book.title}')
        except Exception as e:
            print('Автор не найден')

def author_and_books():
    with Session(engine) as session:
        books = session.query(Book).all()
        for book in books:
            print(f'{book.title} == {book.author.name}')

def years():
    with Session(engine) as session:
        books = session.query(Book).filter(Book.published_year >= 1900)
        for book in books:
            print(f'{book.author.name} == {book.title}')
        
def author_have_books2():
    with Session(engine) as session:
        authors = session.query(Author).all()
        for aut in authors:
            if len(aut.books) > 1:
                print(f'у {aut.name} больше 1 книги')

def count_books_author():
    with Session(engine) as session:
        authors = session.query(Author).all()
        for aut in authors:
            print(f'{aut.name} == {len(aut.books)} книг')

create_authots()
create_books()

#  ---- <3 Вызовите функцию <3 ---- 

# Добавление авторов и книг
create_authots()
create_books()

# Вывод книг конкретного автора
# get_book_for_authoe()

# Вывод всех книг с авторами
# author_and_books()

# Книги после 1900 года
# years()

# Авторы с более чем одной книгой
# author_have_books2()

# Количество книг у каждого автора
# count_books_author()
