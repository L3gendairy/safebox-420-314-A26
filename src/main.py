# Sélecteur de test : écrire le nom d'un fichier de tests/ (sans .py)
# Choix : "test_servo", "test_buzzer", "test_oled",
#         "test_ldr", "test_pir", "test_matrix"
TEST = "test_encoder"

print("Lancement de", TEST)
__import__("tests." + TEST)  # importer le module exécute le test
