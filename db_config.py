import mysql.connector

def get_database_connection():
  connection = mysql.connector.connect(
     host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
     user="3eSi8teWUYGYcBy.root",
     password="weYx1iVpK0l0Huq7",
     database="student_task_manager",
     port=4000
    )
  return connection 

