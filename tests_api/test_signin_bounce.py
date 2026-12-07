"""Sign-in bounce detection (no network, no Home Assistant needed)."""

from custom_components.powerquartier.api import is_signin_bounce

APP_METADATA = '1b:["$","$L45",null,{"appMetadata":{"logoutRedirectUrl":"/auth/signin"}}]'


def test_plain_page_with_next_redirect_text_is_no_bounce():
    text = APP_METADATA + '\n2:"NEXT_REDIRECT"'
    assert not is_signin_bounce("/de-AT", text)


def test_redirect_digest_is_a_bounce():
    text = '0:{"digest":"NEXT_REDIRECT;replace;/de-AT/auth/signin;307;"}'
    assert is_signin_bounce("/de-AT", text)


def test_final_path_on_signin_is_a_bounce():
    assert is_signin_bounce("/de-AT/auth/signin", "")


def test_redirect_elsewhere_is_no_bounce():
    text = APP_METADATA + '\n0:{"digest":"NEXT_REDIRECT;replace;/de-AT/auth/select;307;"}'
    assert not is_signin_bounce("/de-AT", text)
