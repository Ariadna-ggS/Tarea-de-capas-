from core import gestor

def menu_principal():
    """Despliega un menú de control interactivo mediante terminal de texto."""
    while True:
        print('\n' + '='*30)
        print(' SISTEMA DE LOGIN (CONSOLA) ')
        print('='*30)
        print('1. Registrar Usuario')
        print('2. Iniciar Sesión')
        print('3. Listar Usuarios')
        print('4. Salir')
        print('-'*30)
        
        opcion = input('Seleccione una opción: ')
        
        if opcion == '1':
            user = input('Nuevo Usuario: ')
            pwd = input('Nueva Contraseña: ')
            exito, msg = gestor.crear_usuario(user, pwd)
            print(f'\n>> {msg}')
            
        elif opcion == '2':
            user = input('Usuario: ')
            pwd = input('Contraseña: ')
            exito, msg = gestor.login_usuario(user, pwd)
            print(f'\n>> {msg}')
            
        elif opcion == '3':
            print('\n--- Lista de Usuarios ---')
            lista = gestor.listar_usuarios()
            for u in lista:
                print(u)
                
        elif opcion == '4':
            print('Saliendo del sistema de consola...')
            break
        else:
            print('Opción no válida.')
