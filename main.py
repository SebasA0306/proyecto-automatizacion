import pandas as pd #manejar datos
import matplotlib.pyplot as plt #gráficos

def procesar_datos():
    ventas_df=pd.read_csv("ventas.csv") #convierte el archivo en un Data Frame, tabla en python
    if ventas_df.empty:
        print("El archivo está vacío")
        exit()
    else:
        print("Datos cargados correctamente...\n \n")
    #print(df.head(0)) #visualización de los dos primeras filas
    #print(df.info())  #muestra los tipos de datos, si hay valores vación, estructura de la información
    df=ventas_df.dropna()
    ventas_df["total"]=ventas_df["cantidad"]*ventas_df["precio"] #se crea una nueva columna con el cálculo total

    ventas_producto = ventas_df.groupby("producto")["total"].sum().sort_values(ascending=False) #organizo las ventas totales de mayor a menor
    ranking = ventas_producto.reset_index()
    return ranking
ranking=procesar_datos()
print("Procesando información...")
ranking.to_csv("reporte_ventas.csv", index=False)
top3=ranking.head(3)
top3.to_csv("top3_productos.csv", index=False)

plt.figure(figsize=(10,5))
plt.bar(ranking["producto"], ranking["total"])
plt.xticks(rotation=45)
plt.title("Ventas por producto")
plt.xlabel("Producto")
plt.ylabel("Total ventas")

plt.tight_layout()
plt.savefig("grafico_ventas.png")
plt.show()