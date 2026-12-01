import mysql.connector

class MovieReview():
    def __init__(self):
        self.db=mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root",
                    database="movie_db"
        )
        print("connection succesfull")
        self.cursor=self.db.cursor()

    def get(self):
        query="select * from movie_review"
        self.cursor.execute(query)
        print(self.cursor.fetchall())

    def post(self,movie_name,reviewer_name,rating,review,review_date):
        query="insert into movie_review(movie_name,reviewer_name,rating,review,review_date)values(%s,%s,%s,%s,%s)"
        values=(movie_name,reviewer_name,rating,review,review_date)
        self.cursor.execute(query,values)
        self.db.commit()
        print("Post completed")

    def retrieve(self,id):
        query="select * from movie_review where id=%s"
        value=(id,)
        self.cursor.execute(query,value)
        print(self.cursor.fetchone())

    def delete(self,id):
        query="delete from movie_review where id=%s"
        value=(id,)
        self.cursor.execute(query,value)
        print(self.cursor.fetchone())
        self.db.commit()
        print("delete succesfull")

    
        
obj1=MovieReview()
obj1.post(movie_name="IMgame",reviewer_name="shazzam",rating=9.9,review="Must watch",review_date="2020-10-20")
obj1.get()
obj1.retrieve(1)
obj1.delete(1)
