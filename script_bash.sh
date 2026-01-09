#Rodrigo Contreras - 20604523K
while true;do

	clear
	echo ""
	echo "=== MENÚ DE SEGURIDAD ==="
	echo "1) Ver intentos de acceso fallidos"
	echo "2) Listar usuarios activos"
	echo "3) Mostrar puertos abiertos"
	echo "4) Salir"
	read -p "Seleccione una opción (1-4): " opcion

	case $opcion in
		1)
			echo "Listando Accesos Fallidos"
			tail /var/log/apache2/error.log
			read -p "Presione Enter...";;
		2)
			echo "Listando Usuarios Activos (logged in)"
			last | grep logged
			read -p "Presione Enter...";;
		3)
			echo "Mostrando Puertos Abiertos"
			ss -tulnp
			read -p "Presione Enter...";;
		4)
			echo "Saliendo..."
			exit;;
	esac
done
