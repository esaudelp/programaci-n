#Resultado será un Grafo de Calificaciones de Personas
#Cada Nodo es un promedio de Calificaciones
#Cada Persona tiene varias Calificaciones
#Cada Calificación está relacionada con un nodo al promediarse
# En lugar de Colegas sean Calificaciones Las Calificaciones sean de 60 a 100
# 6 personas con varias calificaciones (mas de 3 calificaciones) y al menos 3 promedios diferentes
# Si el promedio es menor que 70, el nodo es rojo

data_json = '''
{
  "persons": [
    {"name": "Javi", "calificaciones": ["60,70,80"]}, 
    {"name": "Gustavo", "calificaciones": ["90,80,40]},
    {"name": "Pablo", "calificaciones": ["80"]},
    {"name": "60", "colleague": ["Gustavo", "Pablo"]},
    {"name": "70", "colleague": ["Javi", "Pablo"]},
    {"name": "80", "colleague": ["Javi", "Gustavo"]},
    {"name": "90", "colleague": ["Pablo"]}
  ]
}
'''