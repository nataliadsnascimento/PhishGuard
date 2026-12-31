from urllib.parse import urlsplit

ALLOWED_SCHEMES = {"http", "https"}


class InvalidURLError(ValueError):
    """URL vazia, malformada ou fora do escopo de análise."""


def validate_url(raw_url: str) -> str:
    if raw_url is None or not raw_url.strip():
        raise InvalidURLError("A URL não pode ser vazia.")

    url = raw_url.strip()

    if not url.isprintable():
        raise InvalidURLError("A URL contém caracteres de controle.")

    if any(char.isspace() for char in url):
        raise InvalidURLError("A URL não pode conter espaços.")

    try:
        parsed = urlsplit(url)
    except ValueError as e:
        raise InvalidURLError("Formato de URL inválido.") from e

    if not parsed.scheme:
        raise InvalidURLError(
            "Informe a URL completa, começando com http:// ou https://."
        )

    if parsed.scheme not in ALLOWED_SCHEMES:
        raise InvalidURLError("Apenas URLs http e https podem ser analisadas.")

    if not parsed.hostname:
        raise InvalidURLError("A URL precisa possuir um hostname.")

    return url
