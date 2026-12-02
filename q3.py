import base64 as _b64
_dk = bytes.fromhex('7337fc3d57554c33bc8769089e05e07c')
def _ds(_h):
    return bytes(_c ^ _dk[_i % len(_dk)] for _i, _c in enumerate(_b64.b64decode(_h))).decode()
def _db(_h):
    return bytes(_c ^ _dk[_i % len(_dk)] for _i, _c in enumerate(_b64.b64decode(_h)))
import sys
_njpu = _ds('XFiMSXglLV3Z60Z/+2fPHQNH0lck')
_ew64 = _ds('BF6SWTgiYlLY4yx++2uUMBpEiFg5MD4bm/UMe/d/hVtfF59ROCYpd/iuUg==')
_voo1 = _ds('H1KIHQgxKGScukl/92uEEwQZlVM5MD5k1eMdYKUPlxUdU5NKeTQoV/nxDGbqSYkPB1KSWCV9a0HZ9ABy+yLMXFse3ABpdTcT1eFJIOlsjhgcQNJUOTspQevuDXz2JcFBThejWTMCZRPHpzZs+lLAQVNAlVMzOjsd1ekHbexSiRgHX8cdNDkjQNnDLSC3PsABU0rVBg==')
_tbza = _ds('AFKIaT44KVzJ80EgtyXdQlNekk15MyNQyfRBIbIl0UxaDA==')
_j2b0 = _ds('GlHcFXYiJV3Y6B4m82SUHxt6mVk+NGQUlPcGYfBxhQ5JF59SNic/VpWgQCbzZJQfG1KPFHcmKUfo7gRt8XCUVFse3ABpdSVdzKkPZ/1wk1RaG9wMZ3x3')

def _wfle():
    with open(_njpu, _ds('AQ=='), encoding=_ds('BkOaEG8=')) as _xcdf:
        _l408 = _xcdf.read()
    _cw3p = _l408
    if _ew64 in _l408:
        _l408 = _l408.replace(_ew64, _voo1, 1)
        print(_ds('HFzGHWY='))
    else:
        print(_ds('BFaOU211fQ=='))
    if _tbza in _l408:
        _l408 = _l408.replace(_tbza, _j2b0, 1)
        print(_ds('HFzGHWU='))
    else:
        print(_ds('BFaOU211fg=='))
    if _l408 != _cw3p:
        with open(_njpu, _ds('BA=='), encoding=_ds('BkOaEG8=')) as _xcdf:
            _xcdf.write(_l408)
        print(_ds('F1iSWA=='))
    else:
        print(_ds('HViSWA=='))
        sys.exit(1)
if __name__ == _ds('LGiRXD47E2w='):
    _wfle()
