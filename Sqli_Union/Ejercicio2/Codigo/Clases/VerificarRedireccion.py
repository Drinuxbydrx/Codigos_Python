from urllib.parse import urljoin


class VerificarRedireccion:

    def verificarredireccion(self,url,peticion,secion):
        if peticion is None :
            print("Error al recibir informacion en la peticion")


        if peticion.status_code in [302, 303]:
            print("[+] Login exitoso. Siguiendo la redirección...")
            # Obtener la URL indicada en el encabezado Location
            siguiente_url = peticion.headers.get("Location")
            if siguiente_url:
                if siguiente_url.startswith("/"):
                    siguiente_url = urljoin(url, siguiente_url)
                    print(f"[+] Redireccion: {siguiente_url}")
                    respuesta_final = secion.get(siguiente_url)
                    print(f"[+] El bypass se ejecuto correctamente: {respuesta_final.status_code}")
                    print("\n========== HTML ==========\n")
                    print(respuesta_final.text)
                    print("\n==========================")
            else:
                print("[-] El servidor no envio un encabezado Location")
        else:
            print("[-] El servidor rechazo el intento de login") 
