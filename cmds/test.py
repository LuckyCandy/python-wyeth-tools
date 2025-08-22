import click
from database.mysql import get_connection


@click.command()
def test():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES")
        for x in cursor:
            click.echo(x)


if __name__ == '__main__':
    test()
