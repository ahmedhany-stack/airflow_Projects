from airflow.sdk import dag, task 


@dag(
        dag_id="first_dag",
)
def first_dag1234():

    @task.python
    def first_task():
        print("This is the first task yesssssss")

    @task.python
    def second_task():
        print("This is the second task")
    
    @task.python
    def third_task():
        print("This is the third task. DAG complete.lmdjksjndnscnjsn!")
    
    
    # Defining task dependencies
    first = first_task()
    second = second_task()
    third = third_task()
    
    first >> second >> third

# Instantiating the DAG
first_dag1234()