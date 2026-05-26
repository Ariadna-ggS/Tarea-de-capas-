from ui import console

if __name__ == '__main__':
    console.menu_principal()
# 
while True:
    print("\n--- GESTIÓN DE USUARIOS ---")
    print("1. Registrar usuario")
    print("2. Iniciar sesión")
    print("3. Listar usuarios")
    print("4. Eliminar usuario")
    print("5. Salir")
    
    opcion = input("Selecciona una opción: ")
    
    if opcion == "1":
        u = input("Usuario: ")
        p = input("Contraseña: ")
        exito, msg = crear_usuario(u, p)
        print(msg)
    elif opcion == "2":
        u = input("Usuario: ")
        p = input("Contraseña: ")
        exito, msg = login_usuario(u, p)
        print(msg)
    elif opcion == "3":
        usuarios = listar_usuarios()
        for us in usuarios:
            print(us)
    elif opcion == "4":
        u = input("Usuario a eliminar: ")
        exito, msg = borrar_usuario(u)
        print(msg)
    elif opcion == "5":
        print("¡Adiós!")
        break
