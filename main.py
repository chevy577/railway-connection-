import mysql.connector 


conexion_local = mysql.connector.connect(

  host="localhost",

  user="root",

  password="",

  database="cine"

)



conexion_railway = mysql.connector.connect(

  host="gondola.proxy.rlwy.net",

  port= "16845",

  user="root",

  password="iUmeNYxdYehuWEVgEegSCHoMHXOPdAKM",

  database="railway"

)

cursor_local = conexion_local.cursor()

cursor_railway = conexion_railway.cursor()



cursor_local.execute("SELECT * FROM genero")

generos = cursor_local.fetchall()



for genero in generos:

  cursor_railway.execute(

    "INSERT INTO genero (id_genero, nom_genero) VALUES (%s, %s)",

    genero

  )



cursor_local.execute("SELECT * FROM peliculas")

peliculas = cursor_local.fetchall()

for peli in peliculas:

  cursor_railway.execute(

    """

    INSERT INTO peliculas 

    (id_pelicula, nom_pelicula, dura_pelicula, doblado, comentario_pelicula, genero_id_genero) 

    VALUES (%s, %s, %s, %s, %s, %s)

    """,

    peli

  )

conexion_railway.commit()

print("✅ Datos migrados correctamente a Railway 🚀")

conexion_local.close()

conexion_railway.close()

