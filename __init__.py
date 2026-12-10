# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")


Para instalar librerias se debe ingresar por terminal a la carpeta "libs"

    pip install <package> -t .

"""
import os


def request(method, url, timeout=None, retries=3, **kwargs):
    import time
    import requests

    if timeout is None:
        timeout = (30, 60 if method.upper() == "GET" else 300)
    elif isinstance(timeout, str):
        timeout = float(timeout)
    if isinstance(timeout, (int, float)):
        timeout = (timeout, timeout)

    last_exception = None
    for attempt in range(retries):
        try:
            return requests.request(method, url, timeout=timeout, **kwargs)
        except requests.exceptions.ConnectTimeout:
            raise Exception(f"Could not connect within {timeout[0]:g} seconds.")
        except requests.exceptions.ReadTimeout:
            raise Exception(f"Server did not respond within {timeout[1]:g} seconds.")
        except requests.exceptions.ConnectionError as error:
            last_exception = error
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            raise Exception(f"Connection error after {retries} attempts: {error}")
    if last_exception:
        raise last_exception


module = GetParams("module")

if module == "pdf2word":

    default_connect_timeout = 30
    default_read_timeout = 300

    timeout_opcional = GetParams("timeout_opcional")
    if timeout_opcional not in (None, ""):
        custom_timeout = float(timeout_opcional)
        if custom_timeout <= 0:
            raise ValueError("timeout_opcional must be greater than zero.")
        sdk_timeout = (custom_timeout, custom_timeout)
    else:
        sdk_timeout = (default_connect_timeout, default_read_timeout)

    app_sid = GetParams("app_sid")
    app_key = GetParams("app_key")
    path_pdf = GetParams("path_pdf")
    path_word = GetParams("path_word")

    try:

        if not app_sid or not app_key:
            raise Exception("Debe indicar app_sid y app_key de GroupDocs.")
        if not path_pdf or not os.path.isfile(path_pdf):
            raise Exception("No se encontro el archivo PDF: " + str(path_pdf))
        if not path_word:
            raise Exception("Debe indicar la ruta del archivo Word de salida.")

        token_response = request(
            "POST",
            "https://api.groupdocs.cloud/connect/token",
            timeout=sdk_timeout,
            data={
                "grant_type": "client_credentials",
                "client_id": app_sid,
                "client_secret": app_key,
            },
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Accept": "application/json",
            },
        )
        access_token = token_response.json().get("access_token")
        if not access_token:
            raise Exception(
                "No se pudo obtener el token de GroupDocs: " + token_response.text
            )

        with open(path_pdf, "rb") as pdf_file:
            pdf_data = pdf_file.read()

        convert_response = request(
            "PUT",
            "https://api.groupdocs.cloud/v2.0/conversion",
            timeout=sdk_timeout,
            params={"format": "docx"},
            headers={
                "Authorization": "Bearer " + access_token,
                "Accept": "application/json",
                "Content-Type": "application/octet-stream",
            },
            data=pdf_data,
        )
        if convert_response.status_code != 200:
            raise Exception(
                "Error al convertir el PDF (HTTP "
                + str(convert_response.status_code)
                + "): "
                + convert_response.text
            )

        with open(path_word, "wb") as word_file:
            word_file.write(convert_response.content)

    except Exception as e:
        PrintException()
        raise e
