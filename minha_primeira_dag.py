from airflow.sdk import dag, task


NOME_DAG = "exercicio-7.1-ANDERSON-DE-PAIVA-OLIVEIRA"


@dag(dag_id=NOME_DAG, schedule=None, catchup=False)
def minha_primeira_dag():
    @task
    def apresentar():
        print("Olá! Meu nome é Anderson.")

    apresentar()


minha_primeira_dag()
