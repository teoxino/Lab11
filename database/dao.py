from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    @staticmethod
    def get_all_stazioni():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita al db")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM stazione"
        cursor.execute(query)

        for row in cursor:
            result.append(Stazione(**row))

        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_tratte_by_anno(year: int):
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore connessione per tratte")
            return result

        cursor = cnx.cursor(dictionary=True)
        # * prendo solo le tratte inaugurate fino all'anno scelto
        query = """
            SELECT DISTINCT id_stazione1, id_stazione2
            FROM tratta
            WHERE anno <= %s
        """
        cursor.execute(query, (year,))

        for row in cursor:
            result.append((row["id_stazione1"], row["id_stazione2"]))

        cursor.close()
        cnx.close()
        return result
