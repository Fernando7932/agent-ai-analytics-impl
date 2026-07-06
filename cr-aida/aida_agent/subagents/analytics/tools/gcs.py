from google.cloud import storage


def download_gcs_csv(
        bucket_name: str,
        blob_name: str,
    ) -> dict:
    """Descarga un archivo CSV de Google Cloud Storage y retorna su contenido.

    Esta funcion se ejecuta LOCALMENTE en el agente (no en el sandbox),
    por lo que tiene acceso a GCS. Retorna el contenido del archivo
    como texto para que el sandbox pueda procesarlo sin acceso a internet.

    Args:
        bucket_name: Nombre del bucket de GCS (ej: "mi-bucket").
        blob_name: Ruta del archivo dentro del bucket
                   (ej: "carpeta/archivo.csv").

    Returns:
        Un diccionario con:
        - status: "success" o "error"
        - file_name: nombre del archivo descargado
        - content: contenido del archivo como texto (solo si status es success)
        - error: mensaje de error (solo si status es error)
    """
    try:
        client = storage.Client()
        bucket = client.bucket(bucket_name)
        blob = bucket.blob(blob_name)

        content = blob.download_as_text()

        file_name = blob_name.split("/")[-1]

        return {
            "status": "success",
            "file_name": file_name,
            "content": content,
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
        }
