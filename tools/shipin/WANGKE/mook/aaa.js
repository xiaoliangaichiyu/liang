function n(t, e) {
    function r(t, e) {
        var r = "";
        if ("object" == typeof t)
            for (var n = 0; n < t.length; n++)
                r += String.fromCharCode(t[n]);
        t = r || t;
        for (var i, o, s = new Uint8Array(t.length), a = e.length, n = 0; n < t.length; n++)
            o = n % a,
                i = t[n],
                i = i.toString().charCodeAt(0),
                s[n] = i ^ e.charCodeAt(o);
        return s
    }

    function n(t) {
        var e = "";
        if ("object" == typeof t)
            for (var r = 0; r < t.length; r++)
                e += String.fromCharCode(t[r]);
        t = e || t;
        var n = new Uint8Array(t.length);
        for (r = 0; r < t.length; r++)
            n[r] = t[r].toString().charCodeAt(0);
        var i, o, r = 0;
        for (r = 0; r < n.length; r++)
            0 != (i = n[r] % 3) && r + i < n.length && (o = n[r + 1],
                n[r + 1] = n[r + i],
                n[r + i] = o,
                r = r + i + 1);
        return n
    }

    function i(t) {
        var e = "";
        if ("object" == typeof t)
            for (var r = 0; r < t.length; r++)
                e += String.fromCharCode(t[r]);
        t = e || t;
        var n = new Uint8Array(t.length);
        for (r = 0; r < t.length; r++)
            n[r] = t[r].toString().charCodeAt(0);
        var r = 0
            , i = 0
            , o = 0
            , s = 0;
        for (r = 0; r < n.length; r++)
            o = n[r] % 2,
            o && r++,
                s++;
        var a = new Uint8Array(s);
        for (r = 0; r < n.length; r++)
            o = n[r] % 2,
                a[i++] = o ? n[r++] : n[r];
        return a
    }

    function o(t, e) {
        var r = 0
            , n = 0
            , i = 0
            , o = 0
            , s = "";
        if ("object" == typeof t)
            for (var r = 0; r < t.length; r++)
                s += String.fromCharCode(t[r]);
        t = s || t;
        var a = new Uint8Array(t.length);
        for (r = 0; r < t.length; r++)
            a[r] = t[r].toString().charCodeAt(0);
        for (r = 0; r < t.length; r++)
            if (0 != (o = a[r] % 5) && 1 != o && r + o < a.length && (i = a[r + 1],
                n = r + 2,
                a[r + 1] = a[r + o],
                a[o + r] = i,
            (r = r + o + 1) - 2 > n))
                for (; n < r - 2; n++)
                    a[n] = a[n] ^ e.charCodeAt(n % e.length);
        for (r = 0; r < t.length; r++)
            a[r] = a[r] ^ e.charCodeAt(r % e.length);
        return a
    }

    for (var s = {
        data: {
            info: t
        }
    }, a = {
        q: r,
        h: n,
        m: i,
        k: o
    }, l = s.data.info, u = l.substring(l.length - 4).split(""), c = 0; c < u.length; c++)
        u[c] = u[c].toString().charCodeAt(0) % 4;
    u.reverse();
    for (var d = [], c = 0; c < u.length; c++)
        d.push(l.substring(u[c] + 1, u[c] + 2)),
            l = l.substring(0, u[c] + 1) + l.substring(u[c] + 2);
    s.data.encrypt_table = d,
        s.data.key_table = [];
    for (var c in s.data.encrypt_table)
        "q" != s.data.encrypt_table[c] && "k" != s.data.encrypt_table[c] || (s.data.key_table.push(l.substring(l.length - 12)),
            l = l.substring(0, l.length - 12));
    s.data.key_table.reverse(),
        s.data.info = l;
    var f = new Array(-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 62, -1, -1, -1, 63, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, -1, -1, -1, -1, -1, -1, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, -1, -1, -1, -1, -1, -1, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, -1, -1, -1, -1, -1);
    s.data.info = function (t) {
        var e, r, n, i, o, s, a;
        for (s = t.length,
                 o = 0,
                 a = ""; o < s;) {
            do {
                e = f[255 & t.charCodeAt(o++)]
            } while (o < s && -1 == e);
            if (-1 == e)
                break;
            do {
                r = f[255 & t.charCodeAt(o++)]
            } while (o < s && -1 == r);
            if (-1 == r)
                break;
            a += String.fromCharCode(e << 2 | (48 & r) >> 4);
            do {
                if (61 == (n = 255 & t.charCodeAt(o++)))
                    return a;
                n = f[n]
            } while (o < s && -1 == n);
            if (-1 == n)
                break;
            a += String.fromCharCode((15 & r) << 4 | (60 & n) >> 2);
            do {
                if (61 == (i = 255 & t.charCodeAt(o++)))
                    return a;
                i = f[i]
            } while (o < s && -1 == i);
            if (-1 == i)
                break;
            a += String.fromCharCode((3 & n) << 6 | i)
        }
        return a
    }(s.data.info);
    for (var c in s.data.encrypt_table) {
        var h = s.data.encrypt_table[c];
        if ("q" == h || "k" == h) {
            var p = s.data.key_table.pop();
            s.data.info = a[s.data.encrypt_table[c]](s.data.info, p)
        } else
            s.data.info = a[s.data.encrypt_table[c]](s.data.info)
    }
    if (e)
        return s.data.info;
    var g = "";
    for (c = 0; c < s.data.info.length; c++)
        g += String.fromCharCode(s.data.info[c]);
    return g
}
t = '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'
console.log(n(t))
t_2 = 'uhmVkQqe9DQNVF4HVCbwDVQNVMjxVFVUdrg=N0gCABzsYp9pT6BkQcu3neda'
console.log(n(t_2,1))

