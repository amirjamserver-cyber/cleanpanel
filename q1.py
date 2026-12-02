import base64 as _b64
_dk = bytes.fromhex('dce47fa711977a606f96517efeed6b74')
def _ds(_h):
    return bytes(_c ^ _dk[_i % len(_dk)] for _i, _c in enumerate(_b64.b64decode(_h))).decode()
def _db(_h):
    return bytes(_c ^ _dk[_i % len(_dk)] for _i, _c in enumerate(_b64.b64decode(_h)))
import http.client
import os
import re
import socket
import threading
_p0kl = _ds('7dZIiSG5Sk5e')
_ghjb = 8891
_zgbv = _ds('7dZIiSG5Sk5e')
_y6wf = 10001
_b7np = os.environ.get(_ds('jqU260bWIz8/wxMyt640MJOpPu5f')) or _ds('sIscxn3/FRMb')
_t737 = re.compile(_ds('qoga1GKtVU9HzWFTx4xGEp3JOYpM7ElWEr8RJaDXREv/uAz6Or9FWlXKNVXX0jdLh7ojhTbLCVxRy3tBjYgIAa6NC94s5R8BA/8lB6WzN1b7uAybL8pQX0y+CiCiz0wor9hB+ju+'))

def _kcc5(_cv3i):

    def _zy44(_lsw4):
        _m0mt = _lsw4.group(1)
        _lw4p = _lsw4.group(2)
        return _ds('qoga1GKtVU8=') + str(_m0mt) + _ds('nA==') + str(_b7np) + _ds('5tBLlC7yFAMd7yEKl4IFSbKLEcI35B8DGuQ4CofQHxivwgveYfJHFxywORGNmVY=') + str(_b7np) + _ds('+pQe03mqVRccsCIQl9A=') + str(_b7np) + _ds('+oIPmnL/CA8C83I=') + str(_lw4p)
    return _t737.sub(_zy44, _cv3i)

def _x99x(_tkfj, _y4qv):
    try:
        while True:
            _p5iz = _tkfj.recv(65536)
            if not _p5iz:
                break
            _y4qv.sendall(_p5iz)
    except Exception:
        pass
    finally:
        try:
            _y4qv.shutdown(socket.SHUT_WR)
        except Exception:
            pass

def _ydim(_nyyr, _f3eu):
    _p5iz = _f3eu
    _nyyr.settimeout(30)
    while _db('0e5yrQ==') not in _p5iz:
        _wx01 = _nyyr.recv(65536)
        if not _wx01:
            return (None, _db(''))
        _p5iz += _wx01
        if len(_p5iz) > 65536:
            return (None, _db(''))
    _dnm6, _dfxj, _hq1f = _p5iz.partition(_db('0e5yrQ=='))
    return (_dnm6 + _db('0e5yrQ=='), _hq1f)

def _q2nv(_d6az, _dnm6, _hq1f):
    try:
        _n03b = socket.create_connection((_zgbv, _y6wf), timeout=30)
    except Exception as _w9x0:
        _we6x = _db('qZQM02PyGw1P4z8fiIwCGL2GE8I=')
        try:
            _d6az.sendall(_db('lLAr9z6mVFFPo2FM3q8KEPyjHtN04BsZYpwSEZCZDhqoySveYfJAQBvzKQrRnQcVtYpyrVL4FBQK+CVTsogFE6iMRYc=') + str(len(_we6x)).encode() + _db('0e5yrQ==') + _we6x)
        except Exception:
            pass
        return
    try:
        _n03b.sendall(_dnm6)
        if _hq1f:
            _n03b.sendall(_hq1f)
        _s1kt = threading.Thread(target=_x99x, args=(_d6az, _n03b), daemon=True)
        _txby = threading.Thread(target=_x99x, args=(_n03b, _d6az), daemon=True)
        _s1kt.start()
        _txby.start()
        _s1kt.join()
        _txby.join()
    except Exception:
        pass
    finally:
        for _n8f4 in (_d6az, _n03b):
            try:
                _n8f4.close()
            except Exception:
                pass

def _pa5t(_d6az, _fzt1, _cthz, _hzeo, _we6x):
    _fnly = http.client.HTTPConnection(_p0kl, _ghjb, timeout=60)
    try:
        _dy0g = {_dq02: _t7ht for _dq02, _t7ht in _hzeo.items() if _dq02.lower() != _ds('tIsM0w==')}
        _fnly.request(_fzt1, _cthz, body=_we6x if _we6x else None, headers=_dy0g)
        _nb9y = _fnly.getresponse()
        _p5iz = _nb9y.read()
        _m663 = (_nb9y.getheader(_ds('n4sR03T5Dk077yEb')) or _ds('')).lower()
        if (_ds('qIEH0z4=') in _m663 or _ds('tpcQyQ==') in _m663 or _ds('toUJxmL0CAkf4g==') in _m663) and _p5iz:
            try:
                _cv3i = _p5iz.decode(_ds('qZAZiik='))
                _y491 = _kcc5(_cv3i)
                if _y491 != _cv3i:
                    _p5iz = _y491.encode(_ds('qZAZiik='))
            except Exception:
                pass
        _amwz = [(_ds('lLAr9z6mVFFPszVe255mfg==') % (_nb9y.status, _nb9y.reason)).encode()]
        for _dq02, _t7ht in _nb9y.getheaders():
            if _dq02.lower() in (_ds('v4sRyXT0DgkA+A=='), _ds('qJYeyWLxHxJC8z8dkYkCGrs='), _ds('v4sR03T5Dk0D8z8ZioU=')):
                continue
            _amwz.append((_ds('+ZdFhzTkd2o=') % (_dq02, _t7ht)).encode())
        _amwz.append((_ds('n4sR03T5Dk0j8z8ZioVRVPmAcq0=') % len(_p5iz)).encode())
        _amwz.append(_db('n4sRyXT0DgkA+GtenYEEB7npdaob'))
        if _fzt1 != _ds('lKE+4w=='):
            _amwz.append(_p5iz)
        _d6az.sendall(_db('').join(_amwz))
    except Exception as _w9x0:
        try:
            _we6x = _db('uZYNyGM=')
            _d6az.sendall(_db('lLAr9z6mVFFPo2FM3q8KEPyjHtN04BsZYpwSEZCZDhqoySveYfJAQBvzKQrRnQcVtYpyrVL4FBQK+CVTsogFE6iMRYc=') + str(len(_we6x)).encode() + _db('0e48yH/5HwMb/z4QxM0IGLOXGqobmnA=') + _we6x)
        except Exception:
            pass
    finally:
        _fnly.close()

def _hlkj(_d6az):
    try:
        _dnm6, _hq1f = _ydim(_d6az, _db(''))
        if _dnm6 is None:
            return
        _ehun = _dnm6.decode(_ds('tZcQiimvT1lCpw==')).split(_ds('0e4='))
        _sz1x = _ehun[0].split(_ds('/A=='))
        if len(_sz1x) < 2:
            return
        _fzt1, _fwok = (_sz1x[0], _sz1x[1])
        _cthz = _fwok.split(_ds('4w=='), 1)[0]
        _hzeo = {}
        for _yd3q in _ehun[1:]:
            if _ds('5sQ=') in _yd3q:
                _dq02, _t7ht = _yd3q.split(_ds('5sQ='), 1)
                _hzeo[_dq02] = _t7ht
        if _cthz == _ds('85MM') or _cthz.startswith(_ds('85MMiA==')):
            _q2nv(_d6az, _dnm6, _hq1f)
            return
        _paxk = int(_hzeo.get(_ds('n4sR03T5Dk0j8z8ZioU='), _ds('7A==')) or 0)
        _we6x = _hq1f
        while len(_we6x) < _paxk:
            _wx01 = _d6az.recv(min(65536, _paxk - len(_we6x)))
            if not _wx01:
                break
            _we6x += _wx01
        _pa5t(_d6az, _fzt1, _fwok, _hzeo, _we6x[:_paxk])
    except Exception:
        pass
    finally:
        try:
            _d6az.close()
        except Exception:
            pass

def _yk7y():
    _d20s = int(os.environ.get(_ds('jKst8w=='), _ds('7dRPlyE=')))
    _dnsn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    _dnsn.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    _dnsn.bind((_ds('7MpPiSG5Sg=='), _d20s))
    _dnsn.listen(128)
    print(_ds('h5cJxEy3DxBP') + str(_d20s), flush=True)
    while True:
        try:
            _d6az, _dfxj = _dnsn.accept()
        except Exception:
            continue
        threading.Thread(target=_hlkj, args=(_d6az,), daemon=True).start()
if __name__ == _ds('g7sSxnj5JT8='):
    _yk7y()
