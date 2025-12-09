# mysqlconnector
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

mysql_url = "mysql+pymysql://user:user123@localhost:3306/delete_me_seeding"

engine = create_engine(url=mysql_url, echo=False)
debug_engine = create_engine(url=mysql_url, echo=True)

My_Session = sessionmaker(engine)
My_Debug_Session = sessionmaker(debug_engine)
