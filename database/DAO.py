from database.DB_connect import DBConnect
from model.categorie import Category
from model.prodotti import Prodotto


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getDateRange():

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = "SELECT distinct (order_date) from orders o order by order_date"

        cursor.execute(query)

        for row in cursor:
            results.append(row["order_date"])

        first = results[0]
        last = results[-1]

        cursor.close()
        conn.close()
        return first, last

    @staticmethod
    def getCategories():

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT c.category_id, c.category_name 
                FROM categories c"""

        cursor.execute(query)

        for row in cursor:
            results.append(Category(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(categoria):

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT distinct p.*
                    FROM products p 
                    WHERE p.category_id = %s"""

        cursor.execute(query, (categoria,))

        for row in cursor:
            results.append(Prodotto(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllArchi(datai, dataf, categoria):

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT t1.id as id1, t2.id as id2, (t1.tot+t2.tot) as peso
                    FROM (SELECT p1.product_id as id, sum(oi1.quantity ) as tot
                    FROM products p1, order_items oi1, orders o1 
                    WHERE p1.product_id = oi1.product_id and oi1.order_id = o1.order_id and o1.order_date BETWEEN %s and %s and p1.category_id = %s
                    group by p1.product_id) t1, 
                    (SELECT p1.product_id as id, sum(oi1.quantity ) as tot
                    FROM products p1, order_items oi1, orders o1 
                    WHERE p1.product_id = oi1.product_id and oi1.order_id = o1.order_id and o1.order_date BETWEEN %s and %s and p1.category_id = %s
                    group by p1.product_id) t2
                    WHERE t1.id <> t2.id and t1.tot<=t2.tot
                    order by peso desc"""

        cursor.execute(query, (datai, dataf, categoria, datai, dataf, categoria))

        for row in cursor:
            results.append((row["id1"], row["id2"], row["peso"]))

        cursor.close()
        conn.close()
        return results

