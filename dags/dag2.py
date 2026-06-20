from airflow.sdk import dag, task 


@dag(
        dag_id="versioned1_dag",
)
def versioned1_dag():

    @task.python
    def first_task1():
        print("This is the first task yesssssss")

    @task.python
    def second_task1():
        print("This is the second task")
    
    @task.python
    def third_task1():
        print("This is the third task. DAG complete.lmdjksjndnscnjsn!")

    @task.python
    def version_task():
        print("version 2")  

    @task.python
    def third_task2():
        print("This is the third task. DAporipfojrjf nfjkkfsdG complete.lmdjksjndnscnjsn!")
        print("dlklasdvh")

    @task.bash
    def third_task3():
        return "echo hollo world"


    # Defining task dependencies
    first = first_task1()
    second = second_task1()
    third = third_task1()
    version=version_task()
    a=third_task2()
    m=third_task3()
   
    first >> second >> third >> version >> a >> m

# Instantiating the DAG
versioned1_dag()