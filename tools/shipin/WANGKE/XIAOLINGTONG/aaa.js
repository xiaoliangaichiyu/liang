
var cy;

!function xxx(t) {
    var e = {};
    function r(n) {
        if (e[n])
            return e[n].exports;
        var i = e[n] = {
            i: n,
            l: !1,
            exports: {}
        };
        return t[n].call(i.exports, i, i.exports, r),
            i.l = !0,
            i.exports
    }
    cy = r
    return r.m = t,
        r.c = e,
        r.d = function (t, e, n) {
            r.o(t, e) || Object.defineProperty(t, e, {
                enumerable: !0,
                get: n
            })
        }
        ,
        r.r = function (t) {
            "undefined" != typeof Symbol && Symbol.toStringTag && Object.defineProperty(t, Symbol.toStringTag, {
                value: "Module"
            }),
                Object.defineProperty(t, "__esModule", {
                    value: !0
                })
        }
        ,
        r.t = function (t, e) {
            if (1 & e && (t = r(t)),
            8 & e)
                return t;
            if (4 & e && "object" == typeof t && t && t.__esModule)
                return t;
            var n = Object.create(null);
            if (r.r(n),
                Object.defineProperty(n, "default", {
                    enumerable: !0,
                    value: t
                }),
            2 & e && "string" != typeof t)
                for (var i in t)
                    r.d(n, i, function (e) {
                        return t[e]
                    }
                        .bind(null, i));
            return n
        }
        ,
        r.n = function (t) {
            var e = t && t.__esModule ? function () {
                        return t.default
                    }
                    : function () {
                        return t
                    }
            ;
            return r.d(e, "a", e),
                e
        }
        ,
        r.o = function (t, e) {
            return Object.prototype.hasOwnProperty.call(t, e)
        }
        ,
        r.p = ""

}({
    cc0f: function (t, e, r) {
        var n;
        !function (i) {
            "use strict";

            function a(t, e) {
                var r = (65535 & t) + (65535 & e);
                return (t >> 16) + (e >> 16) + (r >> 16) << 16 | 65535 & r
            }

            function s(t, e, r, n, i, s) {
                return a((o = a(a(e, t), a(n, s))) << (u = i) | o >>> 32 - u, r);
                var o, u
            }

            function o(t, e, r, n, i, a, o) {
                return s(e & r | ~e & n, t, e, i, a, o)
            }

            function u(t, e, r, n, i, a, o) {
                return s(e & n | r & ~n, t, e, i, a, o)
            }

            function c(t, e, r, n, i, a, o) {
                return s(e ^ r ^ n, t, e, i, a, o)
            }

            function l(t, e, r, n, i, a, o) {
                return s(r ^ (e | ~n), t, e, i, a, o)
            }

            function d(t, e) {
                var r, n, i, s, d;
                t[e >> 5] |= 128 << e % 32,
                    t[14 + (e + 64 >>> 9 << 4)] = e;
                var h = 1732584193
                    , f = -271733879
                    , p = -1732584194
                    , g = 271733878;
                for (r = 0; r < t.length; r += 16)
                    n = h,
                        i = f,
                        s = p,
                        d = g,
                        h = o(h, f, p, g, t[r], 7, -680876936),
                        g = o(g, h, f, p, t[r + 1], 12, -389564586),
                        p = o(p, g, h, f, t[r + 2], 17, 606105819),
                        f = o(f, p, g, h, t[r + 3], 22, -1044525330),
                        h = o(h, f, p, g, t[r + 4], 7, -176418897),
                        g = o(g, h, f, p, t[r + 5], 12, 1200080426),
                        p = o(p, g, h, f, t[r + 6], 17, -1473231341),
                        f = o(f, p, g, h, t[r + 7], 22, -45705983),
                        h = o(h, f, p, g, t[r + 8], 7, 1770035416),
                        g = o(g, h, f, p, t[r + 9], 12, -1958414417),
                        p = o(p, g, h, f, t[r + 10], 17, -42063),
                        f = o(f, p, g, h, t[r + 11], 22, -1990404162),
                        h = o(h, f, p, g, t[r + 12], 7, 1804603682),
                        g = o(g, h, f, p, t[r + 13], 12, -40341101),
                        p = o(p, g, h, f, t[r + 14], 17, -1502002290),
                        h = u(h, f = o(f, p, g, h, t[r + 15], 22, 1236535329), p, g, t[r + 1], 5, -165796510),
                        g = u(g, h, f, p, t[r + 6], 9, -1069501632),
                        p = u(p, g, h, f, t[r + 11], 14, 643717713),
                        f = u(f, p, g, h, t[r], 20, -373897302),
                        h = u(h, f, p, g, t[r + 5], 5, -701558691),
                        g = u(g, h, f, p, t[r + 10], 9, 38016083),
                        p = u(p, g, h, f, t[r + 15], 14, -660478335),
                        f = u(f, p, g, h, t[r + 4], 20, -405537848),
                        h = u(h, f, p, g, t[r + 9], 5, 568446438),
                        g = u(g, h, f, p, t[r + 14], 9, -1019803690),
                        p = u(p, g, h, f, t[r + 3], 14, -187363961),
                        f = u(f, p, g, h, t[r + 8], 20, 1163531501),
                        h = u(h, f, p, g, t[r + 13], 5, -1444681467),
                        g = u(g, h, f, p, t[r + 2], 9, -51403784),
                        p = u(p, g, h, f, t[r + 7], 14, 1735328473),
                        h = c(h, f = u(f, p, g, h, t[r + 12], 20, -1926607734), p, g, t[r + 5], 4, -378558),
                        g = c(g, h, f, p, t[r + 8], 11, -2022574463),
                        p = c(p, g, h, f, t[r + 11], 16, 1839030562),
                        f = c(f, p, g, h, t[r + 14], 23, -35309556),
                        h = c(h, f, p, g, t[r + 1], 4, -1530992060),
                        g = c(g, h, f, p, t[r + 4], 11, 1272893353),
                        p = c(p, g, h, f, t[r + 7], 16, -155497632),
                        f = c(f, p, g, h, t[r + 10], 23, -1094730640),
                        h = c(h, f, p, g, t[r + 13], 4, 681279174),
                        g = c(g, h, f, p, t[r], 11, -358537222),
                        p = c(p, g, h, f, t[r + 3], 16, -722521979),
                        f = c(f, p, g, h, t[r + 6], 23, 76029189),
                        h = c(h, f, p, g, t[r + 9], 4, -640364487),
                        g = c(g, h, f, p, t[r + 12], 11, -421815835),
                        p = c(p, g, h, f, t[r + 15], 16, 530742520),
                        h = l(h, f = c(f, p, g, h, t[r + 2], 23, -995338651), p, g, t[r], 6, -198630844),
                        g = l(g, h, f, p, t[r + 7], 10, 1126891415),
                        p = l(p, g, h, f, t[r + 14], 15, -1416354905),
                        f = l(f, p, g, h, t[r + 5], 21, -57434055),
                        h = l(h, f, p, g, t[r + 12], 6, 1700485571),
                        g = l(g, h, f, p, t[r + 3], 10, -1894986606),
                        p = l(p, g, h, f, t[r + 10], 15, -1051523),
                        f = l(f, p, g, h, t[r + 1], 21, -2054922799),
                        h = l(h, f, p, g, t[r + 8], 6, 1873313359),
                        g = l(g, h, f, p, t[r + 15], 10, -30611744),
                        p = l(p, g, h, f, t[r + 6], 15, -1560198380),
                        f = l(f, p, g, h, t[r + 13], 21, 1309151649),
                        h = l(h, f, p, g, t[r + 4], 6, -145523070),
                        g = l(g, h, f, p, t[r + 11], 10, -1120210379),
                        p = l(p, g, h, f, t[r + 2], 15, 718787259),
                        f = l(f, p, g, h, t[r + 9], 21, -343485551),
                        h = a(h, n),
                        f = a(f, i),
                        p = a(p, s),
                        g = a(g, d);
                return [h, f, p, g]
            }

            function h(t) {
                var e, r = "", n = 32 * t.length;
                for (e = 0; e < n; e += 8)
                    r += String.fromCharCode(t[e >> 5] >>> e % 32 & 255);
                return r
            }

            function f(t) {
                var e, r = [];
                for (r[(t.length >> 2) - 1] = void 0,
                         e = 0; e < r.length; e += 1)
                    r[e] = 0;
                var n = 8 * t.length;
                for (e = 0; e < n; e += 8)
                    r[e >> 5] |= (255 & t.charCodeAt(e / 8)) << e % 32;
                return r
            }

            function p(t) {
                var e, r, n = "";
                for (r = 0; r < t.length; r += 1)
                    e = t.charCodeAt(r),
                        n += "0123456789abcdef".charAt(e >>> 4 & 15) + "0123456789abcdef".charAt(15 & e);
                return n
            }

            function g(t) {
                return unescape(encodeURIComponent(t))
            }

            function v(t) {
                return function (t) {
                    return h(d(f(t), 8 * t.length))
                }(g(t))
            }

            function m(t, e) {
                return function (t, e) {
                    var r, n, i = f(t), a = [], s = [];
                    for (a[15] = s[15] = void 0,
                         i.length > 16 && (i = d(i, 8 * t.length)),
                             r = 0; r < 16; r += 1)
                        a[r] = 909522486 ^ i[r],
                            s[r] = 1549556828 ^ i[r];
                    return n = d(a.concat(f(e)), 512 + 8 * e.length),
                        h(d(s.concat(n), 640))
                }(g(t), g(e))
            }

            function y(t, e, r) {
                return e ? r ? m(e, t) : p(m(e, t)) : r ? v(t) : p(v(t))
            }

            void 0 === (n = function () {
                return y
            }
                .call(e, r, e, t)) || (t.exports = n)
        }()
    },
    ffdf: function (t, r, n) {
        "use strict";
        n.r(r),
            n.d(r, "version", (function () {
                    return i
                }
            )),
            n.d(r, "VERSION", (function () {
                    return a
                }
            )),
            n.d(r, "atob", (function () {
                    return C
                }
            )),
            n.d(r, "atobPolyfill", (function () {
                    return x
                }
            )),
            n.d(r, "btoa", (function () {
                    return m
                }
            )),
            n.d(r, "btoaPolyfill", (function () {
                    return v
                }
            )),
            n.d(r, "fromBase64", (function () {
                    return M
                }
            )),
            n.d(r, "toBase64", (function () {
                    return w
                }
            )),
            n.d(r, "utob", (function () {
                    return S
                }
            )),
            n.d(r, "encode", (function () {
                    return w
                }
            )),
            n.d(r, "encodeURI", (function () {
                    return A
                }
            )),
            n.d(r, "encodeURL", (function () {
                    return A
                }
            )),
            n.d(r, "btou", (function () {
                    return L
                }
            )),
            n.d(r, "decode", (function () {
                    return M
                }
            )),
            n.d(r, "isValid", (function () {
                    return F
                }
            )),
            n.d(r, "fromUint8Array", (function () {
                    return _
                }
            )),
            n.d(r, "toUint8Array", (function () {
                    return D
                }
            )),
            n.d(r, "extendString", (function () {
                    return U
                }
            )),
            n.d(r, "extendUint8Array", (function () {
                    return B
                }
            )),
            n.d(r, "extendBuiltins", (function () {
                    return j
                }
            )),
            n.d(r, "Base64", (function () {
                    return G
                }
            ));
        const i = "3.7.7"
            , a = i
            , s = "function" == typeof e
            , o = "function" == typeof TextDecoder ? new TextDecoder : void 0
            , u = "function" == typeof TextEncoder ? new TextEncoder : void 0
            , c = Array.prototype.slice.call("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=")
            , l = (t => {
                    let e = {};
                    return t.forEach((t, r) => e[t] = r),
                        e
                }
            )(c)
            , d = /^(?:[A-Za-z\d+\/]{4})*?(?:[A-Za-z\d+\/]{2}(?:==)?|[A-Za-z\d+\/]{3}=?)?$/
            , h = String.fromCharCode.bind(String)
            ,
            f = "function" == typeof Uint8Array.from ? Uint8Array.from.bind(Uint8Array) : t => new Uint8Array(Array.prototype.slice.call(t, 0))
            , p = t => t.replace(/=/g, "").replace(/[+\/]/g, t => "+" == t ? "-" : "_")
            , g = t => t.replace(/[^A-Za-z0-9\+\/]/g, "")
            , v = t => {
                let e, r, n, i, a = "";
                const s = t.length % 3;
                for (let o = 0; o < t.length;) {
                    if ((r = t.charCodeAt(o++)) > 255 || (n = t.charCodeAt(o++)) > 255 || (i = t.charCodeAt(o++)) > 255)
                        throw new TypeError("invalid character found");
                    e = r << 16 | n << 8 | i,
                        a += c[e >> 18 & 63] + c[e >> 12 & 63] + c[e >> 6 & 63] + c[63 & e]
                }
                return s ? a.slice(0, s - 3) + "===".substring(s) : a
            }
            , m = "function" == typeof btoa ? t => btoa(t) : s ? t => e.from(t, "binary").toString("base64") : v
            , y = s ? t => e.from(t).toString("base64") : t => {
                let e = [];
                for (let r = 0, n = t.length; r < n; r += 4096)
                    e.push(h.apply(null, t.subarray(r, r + 4096)));
                return m(e.join(""))
            }
            , _ = (t, e = !1) => e ? p(y(t)) : y(t)
            , b = t => {
                if (t.length < 2)
                    return (e = t.charCodeAt(0)) < 128 ? t : e < 2048 ? h(192 | e >>> 6) + h(128 | 63 & e) : h(224 | e >>> 12 & 15) + h(128 | e >>> 6 & 63) + h(128 | 63 & e);
                var e = 65536 + 1024 * (t.charCodeAt(0) - 55296) + (t.charCodeAt(1) - 56320);
                return h(240 | e >>> 18 & 7) + h(128 | e >>> 12 & 63) + h(128 | e >>> 6 & 63) + h(128 | 63 & e)
            }
            , E = /[\uD800-\uDBFF][\uDC00-\uDFFFF]|[^\x00-\x7F]/g
            , S = t => t.replace(E, b)
            , T = s ? t => e.from(t, "utf8").toString("base64") : u ? t => y(u.encode(t)) : t => m(S(t))
            , w = (t, e = !1) => e ? p(T(t)) : T(t)
            , A = t => w(t, !0)
            , R = /[\xC0-\xDF][\x80-\xBF]|[\xE0-\xEF][\x80-\xBF]{2}|[\xF0-\xF7][\x80-\xBF]{3}/g
            , k = t => {
                switch (t.length) {
                    case 4:
                        var e = ((7 & t.charCodeAt(0)) << 18 | (63 & t.charCodeAt(1)) << 12 | (63 & t.charCodeAt(2)) << 6 | 63 & t.charCodeAt(3)) - 65536;
                        return h(55296 + (e >>> 10)) + h(56320 + (1023 & e));
                    case 3:
                        return h((15 & t.charCodeAt(0)) << 12 | (63 & t.charCodeAt(1)) << 6 | 63 & t.charCodeAt(2));
                    default:
                        return h((31 & t.charCodeAt(0)) << 6 | 63 & t.charCodeAt(1))
                }
            }
            , L = t => t.replace(R, k)
            , x = t => {
                if (t = t.replace(/\s+/g, ""),
                    !d.test(t))
                    throw new TypeError("malformed base64.");
                t += "==".slice(2 - (3 & t.length));
                let e, r, n, i = "";
                for (let a = 0; a < t.length;)
                    e = l[t.charAt(a++)] << 18 | l[t.charAt(a++)] << 12 | (r = l[t.charAt(a++)]) << 6 | (n = l[t.charAt(a++)]),
                        i += 64 === r ? h(e >> 16 & 255) : 64 === n ? h(e >> 16 & 255, e >> 8 & 255) : h(e >> 16 & 255, e >> 8 & 255, 255 & e);
                return i
            }
            , C = "function" == typeof atob ? t => atob(g(t)) : s ? t => e.from(t, "base64").toString("binary") : x
            , I = s ? t => f(e.from(t, "base64")) : t => f(C(t).split("").map(t => t.charCodeAt(0)))
            , D = t => I(P(t))
            , O = s ? t => e.from(t, "base64").toString("utf8") : o ? t => o.decode(I(t)) : t => L(C(t))
            , P = t => g(t.replace(/[-_]/g, t => "-" == t ? "+" : "/"))
            , M = t => O(P(t))
            , F = t => {
                if ("string" != typeof t)
                    return !1;
                const e = t.replace(/\s+/g, "").replace(/={0,2}$/, "");
                return !/[^\s0-9a-zA-Z\+/]/.test(e) || !/[^\s0-9a-zA-Z\-_]/.test(e)
            }
            , N = t => ({
                value: t,
                enumerable: !1,
                writable: !0,
                configurable: !0
            })
            , U = function () {
                const t = (t, e) => Object.defineProperty(String.prototype, t, N(e));
                t("fromBase64", (function () {
                        return M(this)
                    }
                )),
                    t("toBase64", (function (t) {
                            return w(this, t)
                        }
                    )),
                    t("toBase64URI", (function () {
                            return w(this, !0)
                        }
                    )),
                    t("toBase64URL", (function () {
                            return w(this, !0)
                        }
                    )),
                    t("toUint8Array", (function () {
                            return D(this)
                        }
                    ))
            }
            , B = function () {
                const t = (t, e) => Object.defineProperty(Uint8Array.prototype, t, N(e));
                t("toBase64", (function (t) {
                        return _(this, t)
                    }
                )),
                    t("toBase64URI", (function () {
                            return _(this, !0)
                        }
                    )),
                    t("toBase64URL", (function () {
                            return _(this, !0)
                        }
                    ))
            }
            , j = () => {
                U(),
                    B()
            }
            , G = {
                version: i,
                VERSION: a,
                atob: C,
                atobPolyfill: x,
                btoa: m,
                btoaPolyfill: v,
                fromBase64: M,
                toBase64: w,
                encode: w,
                encodeURI: A,
                encodeURL: A,
                utob: S,
                btou: L,
                decode: M,
                isValid: F,
                fromUint8Array: _,
                toUint8Array: D,
                extendString: U,
                extendUint8Array: B,
                extendBuiltins: j
            }
    }
})


ce = cy("ffdf")
le = cy("cc0f")
de = {
    encrypt: function (t) {
        var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : "appbgzjnopv1917";
        t = ce.encode(t);
        for (var r = Math.floor(t.length / 2), n = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=", i = n.split("").reduce((function (t, e, r) {
                return t[e] = r,
                    t
            }
        ), {}), a = Math.floor(64 * Math.random()), s = n[a], o = le(e + s).substr(a % 8, a % 8 + 7).split("").map((function (t) {
                return t.charCodeAt()
            }
        )), u = "", c = 0, l = 0; l < t.length; l++)
            u += n[((c = c == o.length ? 0 : c) + i[t[l]] + o[c++]) % 65],
            r && (u += t.slice(l + 1, l + 1 + r),
                l += r);
        return encodeURIComponent(s + u)
    },
    decode: function (t) {
        var e = arguments.length > 1 && void 0 !== arguments[1] ? arguments[1] : "appbgzjnopv1917";
        e = le(e);
        var r = 3
            , n = +(t = decodeURIComponent(t)).substr(-r)[1]
            , i = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="
            , a = i.split("").reduce((function (t, e, r) {
                return t[e] = r,
                    t
            }
        ), {})
            , s = t[0]
            , o = i.indexOf(s)
            , u = le(e + s).substr(o % 8, o % 8 + 7).split("").map((function (t) {
                return t.charCodeAt()
            }
        ));
        t = t.substr(1, t.length - r - 1);
        for (var c = "", l = 0, d = 0, h = 0; h < t.length; h++) {
            for (d = d == u.length ? 0 : d,
                     l = a[t[h]] - d - u[d++]; l < 0;)
                l += 65;
            c += i[l],
            n && (c += t.slice(h + 1, h + 1 + n),
                h += n)
        }
        return ce.decode(c)
    }
}
N = function (t, e) {
    if ("string" == typeof t && t.startsWith("[xiaoe]")) {
        var r = de && de.decode(t.substring("[xiaoe]".length, t.length), e)
            , n = /#EXT-X-KEY:[^\n]*URI="(.*)"[^\n]*\n/i
            , i = r.match(n);
        return i && "" === i[1] && (r = r.replace(n, "")),
        "string" == typeof r && r.indexOf("#EXTM3U"),
            r
    }
    return t
}

e = 'app4nseessp8638'

function r(n) {
    if (e[n])
        return e[n].exports;
    var i = e[n] = {
        i: n,
        l: !1,
        exports: {}
    };
    return t[n].call(i.exports, i, i.exports, r),
        i.l = !0,
        i.exports
}

console.log(N(t, e))
console.log(" 是否为全局函数：", typeof global.N !== "undefined");

