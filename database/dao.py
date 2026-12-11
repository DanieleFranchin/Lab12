from copy import deepcopy

from database.DB_connect import DBConnect
from database.MagazzinoDAO import Magazzino

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def cerca_magazzini():
        db = DBConnect.get_connection()
        cursore = db.cursor()
        query = "SELECT * FROM magazzino"
        cursore.execute(query)
        result = {}
        for row in cursore.fetchall():
            magazzino = Magazzino(
                id = row[0],
                nome = row[1],
                città = row[2],
                superficie = row[3],
                capienza = row[4],
                attivo = row[5]
            )
            result[row[0]] = magazzino
        return result

    @staticmethod
    def cerca_rotte(year):
        db = DBConnect.get_connection()
        cursore = db.cursor()
        query = f"SELECT id_magazzino1, id_magazzino2, distanza, tipo_strada FROM rotta WHERE anno <={year}"
        cursore.execute(query)
        result = []
        for row in cursore.fetchall():
            tratta = []
            tratta.append(row[0])
            tratta.append(row[1])
            if row[3] == "sterrata":
                tratta.append(round(float(row[2])*2.0, 2))
            if row[3] == "statale":
                tratta.append(round(float(row[2])*1.5, 2))
            if row[3] == "autostrada":
                tratta.append(round(float(row[2]), 2))
            result.append(deepcopy(tratta))
        return result
