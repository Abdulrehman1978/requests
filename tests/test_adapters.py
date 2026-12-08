from pathlib import Path

import pytest

import requests.adapters


def test_request_url_handles_leading_path_separators():
    """See also https://github.com/psf/requests/issues/6643."""
    a = requests.adapters.HTTPAdapter()
    p = requests.Request(method="GET", url="http://127.0.0.1:10000//v:h").prepare()
    assert "//v:h" == a.request_url(p, {})


@pytest.mark.parametrize(
    "is_dir, pool_key", [(False, "ca_certs"), (True, "ca_cert_dir")]
)
def test_pathlike_verify_sets_ca_pool_key(is_dir, pool_key):
    ca_path = Path(".") if is_dir else Path("ca_bundle.pem")
    request = requests.Request("GET", "https://example.invalid/").prepare()
    connection_pool = requests.adapters.HTTPAdapter().get_connection_with_tls_context(
        request, ca_path
    )

    assert getattr(connection_pool, pool_key) == str(ca_path)
