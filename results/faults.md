# Minimised faults

Each row is one distinct fault: a reduced program (identifiers shown as x, numbers as 0) on which the highlighter gives a token the wrong class. *Present in* lists the versions that still get it wrong, from running the program through every version.

## textmate

403 reduced programs in 22 clusters (same lifetime, same class pair); versions: ee17223e, c92f5cd8, 044bbe66, 8afb8e8e, 58402b2f, 0a088553

| cluster | ref→got | programs (cases) | tokens | present in | fixed by | shortest program |
|---|---|---|---|---|---|---|
| 1 | keyword→plain | 139 (150) | BAD, CATCH, FINALLY, GOOD, IF, KIND ... | ee17223e | c92f5cd8 | `kind Chain { ⏎ }` |
| 2 | plain→string | 124 (124) | COLON, COMMA, DOT, DOT_DOT, EQ_EQ, FAT_ARROW ... | ee17223e | c92f5cd8 | `parts.push("{i % 10}")` |
| 3 | keyword→string | 22 (22) | ELSE, GOOD, IF, NONE, SELF | ee17223e | c92f5cd8 | `drop("{"abcdef":.3}\|{"hé":>4}\|{good}\|{none}")` |
| 4 | number→plain | 19 (20) | FLOAT, INT | ee17223e | c92f5cd8 | `~mask & 0xFF` |
| 5 | string→plain | 17 (17) | STRING, STRING_HEAD, STRING_TAIL | ee17223e | c92f5cd8 | `"outer {"inner {deep}"} done"` |
| 6 | number→string | 16 (16) | FLOAT, INT | ee17223e | c92f5cd8 | `drop("{1.5}")` |
| 7 | string→plain | 13 (13) | FORMAT, FORMAT_HEAD | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("{1:{fill}<5}")` |
| 8 | string→plain | 12 (12) | STRING | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `r""" ⏎     """` |
| 9 | comment→plain | 7 (7) | BLOCK_COMMENT | ee17223e, c92f5cd8 | 044bbe66 | `plant c = 3 + #[ ⏎ ]# 4` |
| 10 | string→error | 6 (6) | STRING | c92f5cd8, 044bbe66 | 8afb8e8e | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| 11 | plain→comment | 5 (5) | COMMA, DOT, IDENT, LPAREN, RPAREN | ee17223e, c92f5cd8 | 044bbe66 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Ra...` |
| 12 | string→number | 5 (5) | FORMAT, FORMAT_HEAD, STRING | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("{1:5.2{w}}")` |
| 13 | plain→number | 3 (4) | DOT | ee17223e, c92f5cd8, 044bbe66, 8afb8e8e, 58402b2f | 0a088553 | `drop(nested.0.1)` |
| 14 | comment→string | 3 (3) | BLOCK_COMMENT | ee17223e, c92f5cd8 | 044bbe66 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| 15 | number→comment | 3 (3) | INT | ee17223e, c92f5cd8 | 044bbe66 | `plant c = 3 + #[ ⏎ ]# 4` |
| 16 | plain→keyword | 2 (2) | IDENT | ee17223e | c92f5cd8 | `drop = 3` |
| 17 | comment→keyword | 2 (2) | BLOCK_COMMENT | c92f5cd8 | 044bbe66 | `#[ ⏎   exactly   as written. ⏎ ]# ⏎ branch first() -> int { ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over...` |
| 18 | string→keyword | 1 (1) | STRING | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(p...` |
| 19 | string→number | 1 (1) | STRING | ee17223e | c92f5cd8 | `app.get("/search", (req) => http.text("q={req.query.get("q") ?? "-"} page={req.query.get("page") ...` |
| 20 | comment→keyword | 1 (1) | BLOCK_COMMENT | ee17223e, c92f5cd8 | 044bbe66 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| 21 | plain→string | 1 (1) | RPAREN | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| 22 | number→plain | 1 (1) | INT | 0a088553 | **open** | `plant (name, 0) = (1, 2)` |

<details><summary>All reduced programs</summary>

| token | ref→got | cases | present in | fixed by | program |
|---|---|---|---|---|---|
| TREE | keyword→plain | 4 | ee17223e | c92f5cd8 | `tree Book : Item { ⏎     if k == 0 { ⏎     } ⏎ } ⏎ for round in 0..2000 { ⏎     for item in cart { ⏎     } ⏎ }` |
| TRAIT | keyword→plain | 4 | ee17223e | c92f5cd8 | `tree Wide { ⏎ } ⏎ trait A1 : A0, B0 {}` |
| SEED | keyword→plain | 2 | ee17223e | c92f5cd8 | `seed net ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0..count { ⏎ }` |
| CATCH | keyword→plain | 2 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| SPAWN | keyword→plain | 2 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| TRY | keyword→plain | 2 | ee17223e | c92f5cd8 | `tree Request { ⏎         try { ⏎     } ⏎     if plant colon = rest.find(":") { ⏎     } ⏎ } ⏎ branch request...` |
| GOOD | keyword→plain | 2 | ee17223e | c92f5cd8 | `tree Request { ⏎             while good { ⏎     } ⏎     if plant colon = rest.find(":") { ⏎     } ⏎ } ⏎ bra...` |
| INT | number→plain | 2 | ee17223e | c92f5cd8 | `plant hex=0xFF` |
| DOT | plain→number | 2 | ee17223e, c92f5cd8, 044bbe66, 8afb8e8e, 58402b2f | 0a088553 | `drop(nested.0.1)` |
| TRAIT | keyword→plain | 1 | ee17223e | c92f5cd8 | `trait Item { ⏎     if k == 0 { ⏎     } ⏎ } ⏎ for round in 0..2000 { ⏎     for item in cart { ⏎     } ⏎ }` |
| TREE | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Food : Item { ⏎     branch cost(qty: int) -> int { ⏎         if qty > 2 { ⏎         } ⏎     } ⏎ } ⏎ tr...` |
| TRAIT | keyword→plain | 1 | ee17223e | c92f5cd8 | `trait Shape { ⏎ } ⏎ tree Square : Rect { ⏎     branch init(side: float) { ⏎     } ⏎ } ⏎ tree Tally { ⏎     ...` |
| TREE | keyword→plain | 1 | ee17223e | c92f5cd8 | `trait Shape { ⏎ } ⏎ tree Circle : Shape { ⏎ } ⏎ tree Square : Rect { ⏎     branch init(side: float) { ⏎    ...` |
| TREE | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Rect : Shape { ⏎ } ⏎ tree Square : Rect { ⏎     branch init(side: float) { ⏎     } ⏎ } ⏎ tree Tally { ...` |
| TREE | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Rect : Shape { ⏎ tree Square : Rect { ⏎     } ⏎     branch add(x: float) { ⏎     } ⏎ } ⏎ for i in 0..1...` |
| TREE | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Rect : Shape { ⏎     branch init(side: float) { ⏎     } ⏎ } ⏎ tree Tally { ⏎     branch add(x: float) ...` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `tree Rect : Shape { ⏎     branch init(side: float) { ⏎     } ⏎     branch add(x: float) { ⏎     } ⏎ } ⏎ for...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `tree Rect : Shape { ⏎     branch init(side: float) { ⏎     } ⏎     branch add(x: float) { ⏎     } ⏎ } ⏎ for...` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed json ⏎ for round in 0..5 { ⏎     for i in 0..20000 { ⏎     } ⏎ }` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `for round in 0..5 { ⏎         records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "score": (i *...` |
| PERCENT | plain→string | 1 | ee17223e | c92f5cd8 | `for round in 0..5 { ⏎         records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "score": (i *...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `for round in 0..5 { ⏎         records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "score": (i *...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `for round in 0..5 { ⏎     for r in back.get("records").list() ?? [] { ⏎         if r.get("active").bool() ?...` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed net.http ⏎ if len(args) > 0 { ⏎ }` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed os ⏎ if len(args) > 0 { ⏎ }` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎         spawn ((c: Connec...` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| MINUS | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| MINUS | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| STAR | plain→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `for i in 0..500000 { ⏎     plant line = "item {i}: {i * 2} ({i % 7:>3})" ⏎ }` |
| STAR | plain→string | 1 | ee17223e | c92f5cd8 | `for i in 0..500000 { ⏎     plant line = "item {i}: {i * 2} ({i % 7:>3})" ⏎ }` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `for i in 0..500000 { ⏎     plant line = "item {i}: {i * 2} ({i % 7:>3})" ⏎ }` |
| PERCENT | plain→string | 1 | ee17223e | c92f5cd8 | `for i in 0..500000 { ⏎     plant line = "item {i}: {i * 2} ({i % 7:>3})" ⏎ }` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `text += "row {i},{i * 3 % 101},{i % 7}\n" ⏎ for i in 0..200000 { ⏎ }` |
| STAR | plain→string | 1 | ee17223e | c92f5cd8 | `text += "row {i},{i * 3 % 101},{i % 7}\n" ⏎ for i in 0..200000 { ⏎ }` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `text += "row {i},{i * 3 % 101},{i % 7}\n" ⏎ for i in 0..200000 { ⏎ }` |
| PERCENT | plain→string | 1 | ee17223e | c92f5cd8 | `text += "row {i},{i * 3 % 101},{i % 7}\n" ⏎ for i in 0..200000 { ⏎ }` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `for i in 0..200000 { ⏎     pieces.push("{i % 1000}") ⏎ }` |
| PERCENT | plain→string | 1 | ee17223e | c92f5cd8 | `for i in 0..200000 { ⏎     pieces.push("{i % 1000}") ⏎ }` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `for i in 0..200000 { ⏎     pieces.push("{i % 1000}") ⏎ }` |
| TREE | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ }` |
| TREE | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Account { ⏎ }` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| IDENT | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| TREE | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| STAR | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed ./settings { load, ConfigError } ⏎ for path in paths { ⏎     try { ⏎     } ⏎ }` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `for path in paths { ⏎     try { ⏎     } catch e: ConfigError { ⏎     } ⏎ }` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `for path in paths { ⏎     try { ⏎     } ⏎ } ⏎ drop("{len(paths) - failed} of {len(paths)} config files are ...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `for path in paths { ⏎     try { ⏎     } ⏎ } ⏎ drop("{len(paths) - failed} of {len(paths)} config files are ...` |
| MINUS | plain→string | 1 | ee17223e | c92f5cd8 | `for path in paths { ⏎     try { ⏎     } ⏎ } ⏎ drop("{len(paths) - failed} of {len(paths)} config files are ...` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed fs ⏎ tree Settings { ⏎ }` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `plant lines = ["{self.path}: {self.message}"] ⏎ tree Settings { ⏎ }` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `plant lines = ["{self.path}: {self.message}"] ⏎ tree Settings { ⏎ }` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     debug: bool = bad ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎ }` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎         return "{self.name} on {self.host}:{self.port}, de...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎         return "{self.name} on {self.host}:{self.port}, de...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎         self.problems.push("'...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎         self.problems.push("'...` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎         self.problems.push("'...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎         self.problems.push("'...` |
| DOT | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| IF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| EQ_EQ | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| LBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| RBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| ELSE | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `conn.write("{(line ?? "").upper()}\n") ⏎ for word in ["plum", "garden", "tree"] { ⏎ }` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `conn.write("{(line ?? "").upper()}\n") ⏎ for word in ["plum", "garden", "tree"] { ⏎ }` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `conn.write("{(line ?? "").upper()}\n") ⏎ for word in ["plum", "garden", "tree"] { ⏎ }` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `spawn (() => { ⏎     while good { ⏎     } ⏎ })()` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `for word in ["plum", "garden", "tree"] { ⏎     drop("client: sent {word}, got {client.read_line() ?? "nothi...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `for word in ["plum", "garden", "tree"] { ⏎     drop("client: sent {word}, got {client.read_line() ?? "nothi...` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `for word in ["plum", "garden", "tree"] { ⏎     drop("client: sent {word}, got {client.read_line() ?? "nothi...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `for word in ["plum", "garden", "tree"] { ⏎     drop("client: sent {word}, got {client.read_line() ?? "nothi...` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed test ⏎ branch test_season_names() { ⏎ } ⏎ branch test_an_empty_bed_has_no_first_plant() { ⏎ }` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed ./models/plant { Plant, Season, season_name } ⏎ branch test_season_names() { ⏎ } ⏎ branch test_an_empt...` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed ./models/bed { Bed } ⏎ branch test_season_names() { ⏎ } ⏎ branch test_an_empty_bed_has_no_first_plant(...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch test_blooming_in_a_season() { ⏎         assert(bad, "a bed with plants has a tallest one") ⏎ }` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `branch test_blooming_in_a_season() { ⏎     plant e = test.throws(() => { ⏎     }) ⏎     assert(e is IndexEr...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `branch test_blooming_in_a_season() { ⏎     plant e = test.throws(() => { ⏎     }) ⏎     assert(e is IndexEr...` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed ./models/plant as plants ⏎ for p in bed.plants { ⏎ }` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| IF | keyword→string | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| GREATER | plain→string | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| LBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| RBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| ELSE | keyword→string | 1 | ee17223e | c92f5cd8 | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| SEED | keyword→plain | 1 | ee17223e | c92f5cd8 | `seed ./plant { Plant, Season } ⏎ tree Bed { ⏎     branch tallest() -> Plant? { ⏎         if len(self.plants...` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Season { Spring, Summer, Autumn, Winter } ⏎ tree Plant { ⏎     branch grow(days: int) { ⏎     } ⏎ } ⏎ ...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Plant { ⏎     branch grow(days: int) { ⏎     } ⏎     branch to_str() -> str => "{self.name} ({self.hei...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Plant { ⏎     branch grow(days: int) { ⏎     } ⏎ } ⏎ branch season_name(s: Season) -> str => match s {...` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| LPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| RPAREN | plain→string | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `plant store = Store(fs.temp_dir() + "/plum-notes-{math.random_int(0, 1000000000)}.json") ⏎ app.post("/notes...` |
| COMMA | plain→string | 1 | ee17223e | c92f5cd8 | `plant store = Store(fs.temp_dir() + "/plum-notes-{math.random_int(0, 1000000000)}.json") ⏎ app.post("/notes...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `branch summary() -> str => "{self.name()}: area {self.area():.2}, perimeter {self.perimeter():.2}" ⏎ tree C...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     done: bool = bad ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) =...` |
| IF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| LBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| RBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| ELSE | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) => t == task) { ⏎       ...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) => t == task) { ⏎       ...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) => t == task) { ⏎       ...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) => t == task) { ⏎       ...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) => t == task) { ⏎       ...` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) => t == task) { ⏎       ...` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Task { ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) => t == task) { ⏎       ...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `root SAMPLE = """ ⏎     """ ⏎ tree Entry { ⏎     branch compare(other: Entry) -> int { ⏎         if self.co...` |
| SELF | keyword→string | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch to_str() -> str => "{self.method} {self.path}" ⏎     branch handle(req: Request...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch reason(status: int) -> str => match status { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎ ...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎                 throw ValueError("more than {MAX_HEADERS} headers") ⏎     branch handle(re...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎         throw ValueError("a body of {size} bytes is over the limit") ⏎     branch handle(r...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎             throw NetError("the connection closed in the middle of a body") ⏎     branch h...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎             throw ValueError("a bad chunk size '{hex}'")  # more than MAX_BODY anyway ⏎   ...` |
| THROW | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎                 throw ValueError("a bad chunk size '{hex}'") ⏎     branch handle(req: Requ...` |
| IF | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     if (headers.get("transfer-encoding") ?? "").lower().contains("chunked") { ⏎     } ⏎ } ...` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎         plant size = try int(length.trim()) ?? -1 ⏎     branch handle(req: Request) -> Res...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎ } ⏎ branch read_chunked(conn: Connection, timeout: float) -> str { ⏎     while good { ⏎   ...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     log_errors: bool = good ⏎     branch handle(req: Request) -> Response { ⏎         for ...` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| INT | number→string | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `match response.status { ⏎     branch choose(name: str, wants: list[Want]) -> Release { ⏎         if plant v...` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| DOT_DOT | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| IF | keyword→plain | 1 | ee17223e | c92f5cd8 | `if (data.get("name").str() ?? "") != name { ⏎     branch choose(name: str, wants: list[Want]) -> Release { ...` |
| BAD | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| IF | keyword→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| EQ_EQ | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| LBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| STRING | string→keyword | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| RBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| ELSE | keyword→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| GOOD | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch orchard_url() -> str { ⏎     if base.starts_with("file://") { ⏎         if not fs.exists(path) or fs...` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch throws(f: () -> none) -> Error { ⏎     try { ⏎     } catch e { ⏎     } ⏎ }` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `root LIMIT = 1_000 ⏎ branch area(s: Shape) -> float { ⏎     return match s { ⏎     } ⏎ } ⏎ try { ⏎ }` |
| FLOAT | number→plain | 1 | ee17223e | c92f5cd8 | `plant ratio: float = 2.5e-3 ⏎ branch area(s: Shape) -> float { ⏎     return match s { ⏎     } ⏎ } ⏎ try { ⏎ }` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `plant numbers = [42, 1_000_000, 0xFF, 0xdead_BEEF, 0o755, 0b1010_0101] ⏎ branch area(s: Shape) -> float { ⏎...` |
| FLOAT | number→plain | 1 | ee17223e | c92f5cd8 | `plant floats = [3.14, 0.5, 1e9, 6.022e23, 2.5e-3, 1E+3, 1_000.000_1] ⏎ branch area(s: Shape) -> float { ⏎  ...` |
| PLUS | plain→string | 1 | ee17223e | c92f5cd8 | `plant greeting = "Hello, {name}! 2 + 2 = {2 + 2}" ⏎ branch area(s: Shape) -> float { ⏎     return match s {...` |
| LBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| COLON | plain→string | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| COMMA | plain→string | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| RBRACE | plain→string | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| STRING_HEAD | string→plain | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| STRING_TAIL | string→plain | 1 | ee17223e | c92f5cd8 | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| STRING_HEAD | string→plain | 1 | ee17223e | c92f5cd8 | `plant poem = """ ⏎     Roses are "red", ⏎     {name} is {len(name)} letters, {ratio:.1} ⏎     """` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `plant poem = """ ⏎     """ ⏎ kind Shape { ⏎ }` |
| TRAIT | keyword→plain | 1 | ee17223e | c92f5cd8 | `trait Named { ⏎ } ⏎ branch area(s: Shape) -> float { ⏎     return match s { ⏎     } ⏎ } ⏎ try { ⏎ }` |
| WEAK | keyword→plain | 1 | ee17223e | c92f5cd8 | `parent: weak Node? = none ⏎ branch area(s: Shape) -> float { ⏎     return match s { ⏎     } ⏎ } ⏎ for i in ...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch area(s: Shape) -> float { ⏎     return match s { ⏎     } ⏎ } ⏎ for i in 0..3 { ⏎     if i == 1 { ⏎  ...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `for i in 0..3 { ⏎     if i == 1 { ⏎     } ⏎ } ⏎ while count > 100 { ⏎ } ⏎ plant label = match count { ⏎ }` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `for i in 0..3 { ⏎     if i == 1 { ⏎     } ⏎ } ⏎ while count > 100 { ⏎ } ⏎ try { ⏎ } catch e: ValueError { ⏎ }` |
| FINALLY | keyword→plain | 1 | ee17223e | c92f5cd8 | `for i in 0..3 { ⏎     if i == 1 { ⏎     } ⏎ } ⏎ while count > 100 { ⏎ } ⏎ try { ⏎ } finally { ⏎ }` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `for i in 0..3 { ⏎     if i == 1 { ⏎     } ⏎ } ⏎ while count > 100 { ⏎ } ⏎ try { ⏎ } ⏎ plant job = spawn ((n...` |
| RETURN | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch counter() -> () -> int { ⏎     return () => { ⏎     } ⏎ }` |
| COLON | plain→string | 1 | ee17223e | c92f5cd8 | `branch outer(base: int) -> int { ⏎ } ⏎ drop(type_of(outer), "{(x: int) => x}")` |
| FAT_ARROW | plain→string | 1 | ee17223e | c92f5cd8 | `branch outer(base: int) -> int { ⏎ } ⏎ drop(type_of(outer), "{(x: int) => x}")` |
| STAR | plain→string | 1 | ee17223e | c92f5cd8 | `for i in 1..=3 { ⏎     for j in 1..=3 { ⏎         line = line + "{i * j} " ⏎     } ⏎ }` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `try { drop(9223372036854775807 + 1) } catch e: OverflowError { show(e) }` |
| CATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `try { drop(9223372036854775807 + 1) } catch e: OverflowError { show(e) }` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `try { drop(1 // 0) } catch e: ZeroDivisionError { show(e) }` |
| TRY | keyword→plain | 1 | ee17223e | c92f5cd8 | `try { drop(5 % 0) } catch e: ZeroDivisionError { show(e) }` |
| FINALLY | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch run(n: int) -> str { ⏎     try { ⏎         if n == 0 { ⏎         } ⏎     } finally { ⏎     } ⏎ } ⏎ w...` |
| FINALLY | keyword→plain | 1 | ee17223e | c92f5cd8 | `try { ⏎     try { ⏎         try { ⏎         } finally { ⏎         } ⏎     } ⏎ } ⏎ try { ⏎     try { ⏎     }...` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch leaves(n: int) -> int { ⏎     while n > 0 { ⏎     } ⏎ } ⏎ branch outer() { ⏎     for i in 0..3 { ⏎  ...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch leaves(n: int) -> int { ⏎     while n > 0 { ⏎     } ⏎ } ⏎ branch outer() { ⏎     for i in 0..3 { ⏎  ...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch leaves(n: int) -> int { ⏎     while n > 0 { ⏎     } ⏎ } ⏎ branch outer() { ⏎     for i in 0..3 { ⏎  ...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch leaves(n: int) -> int { ⏎     while n > 0 { ⏎     } ⏎ } ⏎ branch outer() { ⏎     for i in 0..3 { ⏎  ...` |
| MATCH | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch parse(s: str) -> int { ⏎     try { ⏎     } ⏎ } ⏎ branch action(l: Light) -> str { ⏎     match l { ⏎ ...` |
| FINALLY | keyword→plain | 1 | ee17223e | c92f5cd8 | `for i,x in [1,2,3].enumerate() { ⏎ try { drop(math.sqrt(-1.0)) } catch e: ValueError { drop(e.message) } fi...` |
| TRAIT | keyword→plain | 1 | ee17223e | c92f5cd8 | `for i,x in [1,2,3].enumerate() { ⏎ } ⏎ trait Show { branch to_str() -> str } ⏎ drop(match light { ⏎ })` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `plant bits = 0b1010 + 0o17` |
| FLOAT | number→plain | 1 | ee17223e | c92f5cd8 | `plant small=1.5e-3` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `plant long = [1, 2, ⏎               3] ⏎ plant ages = {"ada": 36, ⏎     "bo": 12} ⏎ drop( ⏎ ) ⏎ kind Direct...` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch answer(reply: str) -> str { ⏎     plant t = spawn ((l: Listener) => { ⏎     })(l) ⏎     try { ⏎     ...` |
| WHILE | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch answer(reply: str) -> str { ⏎     plant t = spawn ((l: Listener) => { ⏎         while (conn.read_lin...` |
| STRING | string→plain | 1 | ee17223e | c92f5cd8 | `app.get("/search", (req) => http.text("q={req.query.get("q") ?? "-"} page={req.query.get("page") ?? "1"}"))...` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/search", (req) => http.text("q={req.query.get("q") ?? "-"} page={req.query.get("page") ?? "1"}"))...` |
| STRING | string→number | 1 | ee17223e | c92f5cd8 | `app.get("/search", (req) => http.text("q={req.query.get("q") ?? "-"} page={req.query.get("page") ?? "1"}"))...` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/users/:id/posts/:post", (req) => http.text("{req.params["id"]}/{req.params["post"]}")) ⏎ try { ⏎ ...` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/users/:id/posts/:post", (req) => http.text("{req.params["id"]}/{req.params["post"]}")) ⏎ try { ⏎ ...` |
| COMMA | plain→string | 1 | ee17223e | c92f5cd8 | `plant dir = fs.temp_dir() + "/plum-http-{math.random_int(0, 1000000000)}" ⏎ try { ⏎ } ⏎ for name in fs.list...` |
| WHILE | keyword→plain | 1 | ee17223e | c92f5cd8 | `while (conn.read_line() ?? "") != "" {} ⏎ try { ⏎ } ⏎ for name in fs.list(dir) { ⏎ }` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Direction { North, East, South, West } ⏎ branch describe(n: int) -> str => match n { ⏎ } ⏎ drop(match ...` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Token { ⏎ } ⏎ tree Lexer { ⏎     branch feed(t: Token) { ⏎         match t { ⏎             End => { ⏎ ...` |
| TRAIT | keyword→plain | 1 | ee17223e | c92f5cd8 | `plant root branch tree trait kind seed` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `plant root branch tree trait kind seed` |
| FINALLY | keyword→plain | 1 | ee17223e | c92f5cd8 | `and or not is as self super throw try catch finally spawn weak` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `and or not is as self super throw try catch finally spawn weak` |
| WEAK | keyword→plain | 1 | ee17223e | c92f5cd8 | `and or not is as self super throw try catch finally spawn weak` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `0 42 1_000_000 0xFF 0xdead_BEEF 0o755 0b1010_0101` |
| FLOAT | number→plain | 1 | ee17223e | c92f5cd8 | `3.14 0.5 1e9 6.022e23 2.5e-3 1E+2 1_000.000_5` |
| PLUS | plain→string | 1 | ee17223e | c92f5cd8 | `"sum: {a + b:>5} map: {m["key"]} nested: {"inner {x}"}"` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `"sum: {a + b:>5} map: {m["key"]} nested: {"inner {x}"}"` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `"sum: {a + b:>5} map: {m["key"]} nested: {"inner {x}"}"` |
| STRING_HEAD | string→plain | 1 | ee17223e | c92f5cd8 | `"sum: {a + b:>5} map: {m["key"]} nested: {"inner {x}"}"` |
| WEAK | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Cache { ⏎     hits: weak int = 0 ⏎ }` |
| WEAK | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Cache { ⏎     owner: weak Cache ⏎ }` |
| SPAWN | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch counter() -> int { ⏎     plant bump = () => { ⏎     } ⏎ } ⏎ plant t = spawn work(21)` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Chain { ⏎ }` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Node { ⏎ } ⏎ kind Doc { ⏎ }` |
| PERCENT | plain→string | 1 | ee17223e | c92f5cd8 | `words.add("w{i % 1000}")` |
| PERCENT | plain→string | 1 | ee17223e | c92f5cd8 | `parts.push("{i % 10}")` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `kind Kind { Round, Square } ⏎ tree Shape { ⏎     branch area() -> float => match self.form { ⏎     } ⏎ }` |
| IDENT | plain→keyword | 1 | ee17223e | c92f5cd8 | `drop = 3` |
| KIND | keyword→plain | 1 | ee17223e | c92f5cd8 | `branch outer() { ⏎     kind K { A } ⏎ }` |
| IDENT | plain→keyword | 1 | ee17223e | c92f5cd8 | `plant empty = null` |
| RETURN | keyword→plain | 1 | ee17223e | c92f5cd8 | `if good { ⏎     return () => n + 1                # a closure over n ⏎ }` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `conn.write("echo: {line ?? ""}\n") ⏎ spawn (() => { ⏎     while piece != none { ⏎     } ⏎ })()` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `results.send("{c.read_line() ?? "?"} / {c.read_line() ?? "?"}") ⏎ spawn (() => { ⏎     while piece != none ...` |
| IF | keyword→plain | 1 | ee17223e | c92f5cd8 | `if (good or bad) and good { ⏎ }` |
| FINALLY | keyword→plain | 1 | ee17223e | c92f5cd8 | `finally { ⏎ } ⏎ match command { ⏎     0..10 => { ⏎     } ⏎ } ⏎ spawn (() => { ⏎ })()` |
| STRING_HEAD | string→plain | 1 | ee17223e | c92f5cd8 | `"outer {"inner {deep}"} done"` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `~mask & 0xFF` |
| FLOAT | number→string | 1 | ee17223e | c92f5cd8 | `drop("{3.7:x}")` |
| FLOAT | number→plain | 1 | ee17223e | c92f5cd8 | `drop(0.1 + 0.2, 1e300 * 10, 2.0 ** 0.5)` |
| FLOAT | number→plain | 1 | ee17223e | c92f5cd8 | `drop(0.0 / 0 == 0.0 / 0, 1.0 / 0 > 1e308)` |
| FLOAT | number→string | 1 | ee17223e | c92f5cd8 | `drop("{3.14159:.2}\|{42:>6}\|{42:<6}\|{42:^6}\|{7:*^9}")` |
| MINUS | plain→string | 1 | ee17223e | c92f5cd8 | `drop("{255:x} {255:X} {8:o} {5:b} {-255:x} {5:.2} {1234.5:e}")` |
| FLOAT | number→string | 1 | ee17223e | c92f5cd8 | `drop("{255:x} {255:X} {8:o} {5:b} {-255:x} {5:.2} {1234.5:e}")` |
| GOOD | keyword→string | 1 | ee17223e | c92f5cd8 | `drop("{"abcdef":.3}\|{"hé":>4}\|{good}\|{none}")` |
| NONE | keyword→string | 1 | ee17223e | c92f5cd8 | `drop("{"abcdef":.3}\|{"hé":>4}\|{good}\|{none}")` |
| EQ_EQ | plain→string | 1 | ee17223e | c92f5cd8 | `drop("[{base64.encode(s)}] [{base64.encode_url(s)}] {base64.decode(base64.encode(s)) == s} {base64.decode_u...` |
| COMMA | plain→string | 1 | ee17223e | c92f5cd8 | `plant dir = fs.temp_dir() + "/plum-fs-test-{math.random_int(0, 1000000000)}" ⏎ for path in [dir + "/missing...` |
| FLOAT | number→plain | 1 | ee17223e | c92f5cd8 | `plant samples: list[Json] = [ ⏎     none, good, bad, 0, -17, 9007199254740993, 1.5, -0.25, 1e300, ⏎ ] ⏎ for...` |
| FLOAT | number→plain | 1 | ee17223e | c92f5cd8 | `try { drop(math.floor(1e300)) } catch e: OverflowError { drop(e.message) }` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `drop("[{path.join(no_parts)}]", "[{path.join([""])}]", path.join(["only"])) ⏎ if windows { ⏎ }` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `drop("[{path.join(no_parts)}]", "[{path.join([""])}]", path.join(["only"])) ⏎ if windows { ⏎ }` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `drop(utf8.code("a"), utf8.code("é"), utf8.code("€"), utf8.code("🍑"), utf8.code(utf8.char(0x10FFFF))) ⏎ for ...` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `for code in [0, 0x7F, 0x80, 0x7FF, 0x800, 0xD7FF, 0xE000, 0xFFFF, 0x10000, 0x10FFFF] { ⏎ }` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `drop(utf8.from_codes([80, 108, 117, 109]), utf8.from_codes([0x1F351, 32, 0x2603])) ⏎ for broken in ["", "ab...` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `for code in [-1, 0x110000, 0xD800, 0xDFFF] { ⏎ }` |
| INT | number→plain | 1 | ee17223e | c92f5cd8 | `for broken in ["", "ab", "🍑🍑", hex.decode("ff"), hex.decode("c3"), hex.decode("eda080")] { ⏎     try { ⏎   ...` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `conn.write("echo: {line ?? ""}\n")` |
| QUESTION_QUESTION | plain→string | 1 | ee17223e | c92f5cd8 | `spawn (() => { ⏎     while good { ⏎     } ⏎ })() ⏎ try { ⏎ } ⏎ spawn (() => { ⏎ })() ⏎ try { ⏎ } ⏎ spawn ((...` |
| LBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/hello/:name", (req) => http.text("hello, {req.params["name"]}")) ⏎ try { ⏎ }` |
| RBRACKET | plain→string | 1 | ee17223e | c92f5cd8 | `app.get("/hello/:name", (req) => http.text("hello, {req.params["name"]}")) ⏎ try { ⏎ }` |
| TRAIT | keyword→plain | 1 | ee17223e | c92f5cd8 | `trait Ranked { ⏎     branch compare(other: Bad) -> int { ⏎     } ⏎ }` |
| TRAIT | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Wide { ⏎ } ⏎ trait A0 { ⏎ }` |
| TRAIT | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Wide { ⏎ } ⏎ trait B0 {}` |
| SLASH_SLASH | plain→string | 1 | ee17223e | c92f5cd8 | `tree Money { ⏎     branch to_str() -> str => "${self.cents // 100}.{self.cents % 100:02}" ⏎ }` |
| PERCENT | plain→string | 1 | ee17223e | c92f5cd8 | `tree Money { ⏎     branch to_str() -> str => "${self.cents // 100}.{self.cents % 100:02}" ⏎ }` |
| RETURN | keyword→plain | 1 | ee17223e | c92f5cd8 | `tree Counter { ⏎     branch adder(step: int) -> () -> int { ⏎         return () => { ⏎         } ⏎     } ⏎ }` |
| PLUS | plain→string | 1 | ee17223e | c92f5cd8 | `drop("{n} + {n} = {n + n}")` |
| FLOAT | number→string | 1 | ee17223e | c92f5cd8 | `drop("{1.5}")` |
| BLOCK_COMMENT | comment→plain | 1 | ee17223e, c92f5cd8 | 044bbe66 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→string | 1 | ee17223e, c92f5cd8 | 044bbe66 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→keyword | 1 | ee17223e, c92f5cd8 | 044bbe66 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→plain | 1 | ee17223e, c92f5cd8 | 044bbe66 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| BLOCK_COMMENT | comment→string | 1 | ee17223e, c92f5cd8 | 044bbe66 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| IDENT | plain→comment | 1 | ee17223e, c92f5cd8 | 044bbe66 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| LPAREN | plain→comment | 1 | ee17223e, c92f5cd8 | 044bbe66 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| DOT | plain→comment | 1 | ee17223e, c92f5cd8 | 044bbe66 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| RPAREN | plain→comment | 1 | ee17223e, c92f5cd8 | 044bbe66 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| COMMA | plain→comment | 1 | ee17223e, c92f5cd8 | 044bbe66 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| BLOCK_COMMENT | comment→keyword | 1 | c92f5cd8 | 044bbe66 | `#[ ⏎   exactly   as written. ⏎ ]# ⏎ branch first() -> int { ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over two lines ]#` |
| BLOCK_COMMENT | comment→plain | 1 | ee17223e, c92f5cd8 | 044bbe66 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ }` |
| BLOCK_COMMENT | comment→plain | 1 | ee17223e, c92f5cd8 | 044bbe66 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over ...` |
| INT | number→comment | 1 | ee17223e, c92f5cd8 | 044bbe66 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant d = #[ inside ]# 4` |
| BLOCK_COMMENT | comment→plain | 1 | ee17223e, c92f5cd8 | 044bbe66 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→string | 1 | ee17223e, c92f5cd8 | 044bbe66 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→keyword | 1 | c92f5cd8 | 044bbe66 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| INT | number→comment | 1 | ee17223e, c92f5cd8 | 044bbe66 | `plant a = #[ in the middle ]# 1` |
| BLOCK_COMMENT | comment→plain | 1 | ee17223e, c92f5cd8 | 044bbe66 | `plant b = 2 #[ after the code, ⏎    onto the next line ]#` |
| BLOCK_COMMENT | comment→plain | 1 | ee17223e, c92f5cd8 | 044bbe66 | `plant c = 3 + #[ ⏎ ]# 4` |
| INT | number→comment | 1 | ee17223e, c92f5cd8 | 044bbe66 | `plant c = 3 + #[ ⏎ ]# 4` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| FORMAT | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→error | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→number | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| STRING | string→error | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bran...` |
| STRING | string→error | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bran...` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `plant raw_block = r""" ⏎     """ ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ }` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| STRING | string→error | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `r"plain \n {x} \u{41}" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `r"""quotes " and "" inside""" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `r""" ⏎     """` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `r""" ⏎     """ ⏎ r""` |
| FORMAT | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("{1:{fill}<5}")` |
| FORMAT | string→number | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("{1:{fill}<5}")` |
| FORMAT_HEAD | string→number | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("{1:5.2{w}}")` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("{3.5:.{digits}}")` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("{1.5:.{2.0}}")` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("[{"plum":<{width}}]")` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| FORMAT | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `for digits in 0..4 { ⏎ } ⏎ drop("{"text":.{2}}\|")` |
| FORMAT | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| FORMAT_HEAD | string→number | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| FORMAT_HEAD | string→plain | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| STRING | string→error | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| STRING | string→error | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| STRING | string→number | 1 | c92f5cd8, 044bbe66 | 8afb8e8e | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| STRING | string→plain | 1 | ee17223e, c92f5cd8, 044bbe66 | 8afb8e8e | `drop(r"{name} stays {name}") ⏎ plant block = r""" ⏎     """` |
| DOT | plain→number | 1 | ee17223e, c92f5cd8, 044bbe66, 8afb8e8e, 58402b2f | 0a088553 | `drop(pair.0, pair?.1, nested.0.1)` |
| DOT | plain→number | 1 | ee17223e, c92f5cd8, 044bbe66, 8afb8e8e, 58402b2f | 0a088553 | `drop(nested.1.1[0])` |
| INT | number→plain | 1 | 0a088553 | **open** | `plant (name, 0) = (1, 2)` |

</details>

## treesitter

174 reduced programs in 25 clusters (same lifetime, same class pair); versions: 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712

| cluster | ref→got | programs (cases) | tokens | present in | fixed by | shortest program |
|---|---|---|---|---|---|---|
| 1 | keyword→plain | 22 (133) | BAD, BRANCH, BREAK, CATCH, ELSE, FINALLY ... | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `good bad true false none` |
| 2 | plain→string | 27 (27) | COLON, COMMA, EQ, EQ_EQ, IDENT, LPAREN ... | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("{1:{w}}")` |
| 3 | keyword→plain | 25 (25) | BRANCH, CATCH, FINALLY, GOOD, KIND, MATCH ... | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop(r"\d+\.\d*{2,3}") ⏎ plant doc = r"""{"name": "plum", "tags": ["a", "b"]}"""` |
| 4 | string→plain | 18 (18) | STRING, STRING_MID, STRING_TAIL | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `r""" ⏎     """` |
| 5 | number→plain | 14 (14) | FLOAT, INT | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ coun...` |
| 6 | keyword→plain | 7 (8) | BRANCH, PLANT | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `while plant w = first_word("") { ⏎ }` |
| 7 | comment→plain | 8 (8) | COMMENT, DOC_COMMENT | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trai...` |
| 8 | comment→plain | 7 (7) | BLOCK_COMMENT | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `plant c = 3 + #[ ⏎ ]# 4` |
| 9 | keyword→plain | 7 (7) | THROW | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b | 88e5aa95 | `branch need(x: int?) -> int { ⏎     plant v = x ?? throw 404 ⏎ }` |
| 10 | number→string | 6 (6) | FLOAT, INT | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("{1.5:.{2.0}}")` |
| 11 | plain→comment | 5 (5) | COMMA, DOT, IDENT, LPAREN, RPAREN | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Ra...` |
| 12 | plain→number | 3 (4) | DOT | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `drop(nested.0.1)` |
| 13 | keyword→plain | 4 (4) | ELSE, GOOD, PLANT | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `match pair { (1, s) => s, else => "" }` |
| 14 | comment→string | 3 (3) | BLOCK_COMMENT | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ ⏎ drop("commented out") ⏎ ]#` |
| 15 | comment→keyword | 3 (3) | BLOCK_COMMENT | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| 16 | number→comment | 3 (3) | INT | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `plant c = 3 + #[ ⏎ ]# 4` |
| 17 | keyword→plain | 1 (2) | NONE | c244377e, 7a39b712 | **open** | `plant (name, 0) = (1, 2) ⏎ plant f: () = none ⏎ (pair.0, pair.1) = (3, 4)` |
| 18 | keyword→plain | 2 (2) | PLANT, TREE | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `plant a = #[ in the middle ]# 1 ⏎ plant b = 2 #[ after the code, ⏎ ]# 4` |
| 19 | string→number | 2 (2) | STRING | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| 20 | keyword→string | 2 (2) | PLANT | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ plant block = r""" ⏎     """` |
| 21 | string→comment | 1 (1) | STRING | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ }...` |
| 22 | string→plain | 1 (1) | STRING | 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `r""" ⏎     """ ⏎ bar"x" ⏎ r""` |
| 23 | string→plain | 1 (1) | STRING | 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `foreign "" { ⏎ }` |
| 24 | string→plain | 1 (1) | STRING | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ } ⏎ foreign "libm.so....` |
| 25 | string→number | 1 (1) | STRING | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ } ⏎ foreign "libm.so....` |

<details><summary>All reduced programs</summary>

| token | ref→got | cases | present in | fixed by | program |
|---|---|---|---|---|---|
| ROOT | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `plant root branch tree trait kind seed` |
| BRANCH | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `plant root branch tree trait kind seed` |
| GOOD | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `plant root branch tree trait kind seed ⏎ good bad true false none` |
| BAD | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `good bad true false none` |
| ELSE | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `if else match for in while break continue return` |
| FOR | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `if else match for in while break continue return` |
| WHILE | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `if else match for in while break continue return` |
| BREAK | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `if else match for in while break continue return` |
| CATCH | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `and or not is as self super throw try catch finally spawn weak` |
| FINALLY | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `and or not is as self super throw try catch finally spawn weak` |
| WEAK | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `and or not is as self super throw try catch finally spawn weak` |
| KIND | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `tree T { ⏎     kind: int ⏎ }` |
| PLANT | keyword→plain | 9 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `try { ⏎ } ⏎ tree T { ⏎     plant x = 1 ⏎ }` |
| GOOD | keyword→plain | 4 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `(Red, good) => Light.Green ⏎ branch withint(t: (int, bool)) -> int => match t { ⏎     match (a, b) { ⏎     ...` |
| PLANT | keyword→plain | 3 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `plant empty = () ⏎ plant one = (5,)` |
| TREE | keyword→plain | 2 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `kind Shape { ⏎ tree Node : Named { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| DOT | plain→number | 2 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `drop(nested.0.1)` |
| PLANT | keyword→plain | 2 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `while plant x = n { ⏎ } ⏎ while plant y = len("abc") { ⏎ }` |
| GOOD | keyword→plain | 2 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `(Green, good) => 2 ⏎ branch d(t: (Shape, (bool, int))) -> int => match t { ⏎ }` |
| NONE | keyword→plain | 2 | c244377e, 7a39b712 | **open** | `plant (name, 0) = (1, 2) ⏎ plant f: () = none ⏎ (pair.0, pair.1) = (3, 4)` |
| BLOCK_COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→string | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→keyword | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| SEED | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `and "strings", plant and # mean nothing in it ]# ⏎ seed math` |
| BLOCK_COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ ⏎ drop("commented out") ⏎ ]#` |
| BLOCK_COMMENT | comment→string | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ ⏎ drop("commented out") ⏎ ]#` |
| IDENT | plain→comment | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| LPAREN | plain→comment | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| DOT | plain→comment | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| RPAREN | plain→comment | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| COMMA | plain→comment | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| BLOCK_COMMENT | comment→keyword | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ ⏎   exactly   as written. ⏎ ]# ⏎ branch first() -> int { ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over two lines ]#` |
| BLOCK_COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ }` |
| BLOCK_COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over ...` |
| INT | number→comment | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant d = #[ inside ]# 4` |
| TREE | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant d = #[ inside ]# 4 ⏎ tree ...` |
| BLOCK_COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→string | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→keyword | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| INT | number→comment | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `plant a = #[ in the middle ]# 1` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `plant a = #[ in the middle ]# 1 ⏎ plant b = 2 #[ after the code, ⏎ ]# 4` |
| BLOCK_COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `plant b = 2 #[ after the code, ⏎    onto the next line ]#` |
| BLOCK_COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `plant c = 3 + #[ ⏎ ]# 4` |
| INT | number→comment | 1 | 24bd1998, 88533d38, 6b300645 | 5ffec10c | `plant c = 3 + #[ ⏎ ]# 4` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STRING_MID | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STAR | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| INT | number→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→number | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→comment | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bran...` |
| PLANT | keyword→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| EQ | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ # Operators ⏎ ...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ plant math_ops...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ plant math_ops...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count += 1 ⏎ k...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count -= 1 ⏎ k...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count *= 2 ⏎ k...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count //= 2 ⏎ ...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count %= 7 ⏎ k...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count **= 2 ⏎ ...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count &= 255 ⏎...` |
| INT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count \|= 1 ⏎ ...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| FLOAT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| FLOAT | number→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ total /= 2.0 ⏎...` |
| COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ # Kinds, trait...` |
| KIND | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| TRAIT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `kind Shape { ⏎ trait Named { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| BRANCH | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     branch name() -> str ⏎     re...` |
| BRANCH | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     branch shout() -> str => self...` |
| DOC_COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| COLON | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     value: int ⏎ } ⏎ branch area(...` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     value: int ⏎ } ⏎ branch area(...` |
| NONE | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| BRANCH | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     branch name() -> str => "leaf...` |
| COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| BRANCH | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `kind Shape { ⏎ branch area(s: Shape) -> float { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| RETURN | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `kind Shape { ⏎     return match s { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| FOR | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e, 7a39b712 | **open** | `kind Shape { ⏎ for i in 0..3 { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| WHILE | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| MATCH | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| MATCH | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| TRY | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| THROW | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| CATCH | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| FINALLY | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| GOOD | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| COMMENT | comment→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| SPAWN | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| PLUS | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| INT | number→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `r"plain \n {x} \u{41}" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `r"""quotes " and "" inside""" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `r""" ⏎     """` |
| STRING | string→plain | 1 | 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `r""" ⏎     """ ⏎ bar"x" ⏎ r""` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("{1:{fill}<5}")` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("{1:5.2{w}}")` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("{1:{w}{w}}")` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("{3.5:.{digits}}")` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("{1:{w}}")` |
| FLOAT | number→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("{1.5:.{2.0}}")` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("[{"plum":<{width}}]")` |
| STRING_TAIL | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("[{"plum":<{width}}]")` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| STRING_MID | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| PLUS | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| INT | number→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| STRING_TAIL | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| IDENT | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| INT | number→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| STAR | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| INT | number→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `for digits in 0..4 { ⏎ } ⏎ drop("{"text":.{2}}\|")` |
| STRING_TAIL | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `for digits in 0..4 { ⏎ } ⏎ drop("{"text":.{2}}\|")` |
| STRING_MID | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| STRING_TAIL | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| STRING | string→number | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `drop(r"\d+\.\d*{2,3}") ⏎ plant doc = r"""{"name": "plum", "tags": ["a", "b"]}"""` |
| LPAREN | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(doc) ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(doc) ⏎ plant block = r""" ⏎     """` |
| LPAREN | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(len(r"\n"), len("\n")) ⏎ plant block = r""" ...` |
| RPAREN | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(len(r"\n"), len("\n")) ⏎ plant block = r""" ...` |
| COMMA | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(len(r"\n"), len("\n")) ⏎ plant block = r""" ...` |
| LPAREN | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(r"" == "") ⏎ plant block = r""" ⏎     """` |
| EQ_EQ | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(r"" == "") ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(r"" == "") ⏎ plant block = r""" ⏎     """` |
| PLANT | keyword→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ plant block = r""" ⏎     """` |
| EQ | plain→string | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442 | 9042331b | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ plant block = r""" ⏎     """` |
| THROW | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b | 88e5aa95 | `plant poem = """ ⏎     """ ⏎ for i in 0..3 { ⏎     if i == 1 { ⏎     } ⏎ } ⏎ branch must(x: int?) -> int =>...` |
| THROW | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b | 88e5aa95 | `plant t = self.peek() ?? throw CalcError("unexpected end")` |
| THROW | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b | 88e5aa95 | `branch show(text: str) { ⏎     show(name ?? throw ValueError("no name")) ⏎     try { ⏎     } ⏎ }` |
| THROW | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b | 88e5aa95 | `branch show(text: str) { ⏎     try { ⏎     } ⏎ } ⏎ plant total = m.get("a") ?? throw KeyError("a")` |
| THROW | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b | 88e5aa95 | `branch need(x: int?) -> int { ⏎     plant v = x ?? throw 404 ⏎ }` |
| THROW | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b | 88e5aa95 | `branch apply(op: str, a: float, b: float) -> float => match op { ⏎ } ⏎ branch lookup(m: map[str, float], ke...` |
| THROW | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b | 88e5aa95 | `plant v: int = throw ValueError("no") ⏎ branch stop() -> int { ⏎ }` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `plant g: (int) -> (int, int) = (n) => (n, n) ⏎ plant (a, (b, _)) = (1, (2, 3))` |
| DOT | plain→number | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `drop(pair.0, pair?.1, nested.0.1)` |
| ELSE | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `match pair { (1, s) => s, else => "" }` |
| DOT | plain→number | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `drop(nested.1.1[0])` |
| ELSE | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `match t { ⏎     (x, y, z) => drop(x) ⏎     else => drop(0) ⏎ }` |
| GOOD | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95 | c244377e | `for item in [(Shape.Circle(1.0), "a"), (Shape.Square(2.0), "b"), (Shape.Circle(3.0), "z")] { ⏎     plant te...` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `branch take() -> int? { ⏎ while plant n = take() { ⏎     } ⏎ }` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `while plant line = ask() { ⏎ } ⏎ while plant now = at { ⏎     if now == 1 { ⏎     } ⏎ }` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `while plant now = at { ⏎     if now == 1 { ⏎     } ⏎ }` |
| STRING | string→plain | 1 | 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `foreign "" { ⏎ }` |
| BRANCH | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ }` |
| STRING | string→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ } ⏎ foreign "libm.so.6" { ⏎ }` |
| STRING | string→number | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ } ⏎ foreign "libm.so.6" { ⏎ }` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `while plant w = first_word("") { ⏎ }` |
| PLANT | keyword→plain | 1 | 24bd1998, 88533d38, 6b300645, 5ffec10c, 78464442, 9042331b, 88e5aa95, c244377e | 7a39b712 | `while plant next = tasks.peek() { ⏎ } ⏎ for i in 0..200 { ⏎ }` |

</details>

## pygments

127 reduced programs in 13 clusters (same lifetime, same class pair); versions: e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f, bc55fc67

| cluster | ref→got | programs (cases) | tokens | present in | fixed by | shortest program |
|---|---|---|---|---|---|---|
| 1 | plain→string | 54 (54) | ARROW, COLON, COMMA, DOT, DOT_DOT, EQ ... | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| 2 | keyword→plain | 6 (35) | KIND, PLANT, ROOT, TREE | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f, bc55fc67 | **open** | `plant root branch tree trait kind seed` |
| 3 | keyword→string | 19 (19) | AS, BRANCH, CATCH, FINALLY, FOR, GOOD ... | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named {...` |
| 4 | string→plain | 12 (12) | STRING | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `r""" ⏎     """` |
| 5 | comment→plain | 7 (7) | BLOCK_COMMENT | e5579e1c, 71ed5413 | 7a1c8923 | `plant c = 3 + #[ ⏎ ]# 4` |
| 6 | plain→comment | 5 (5) | COMMA, DOT, IDENT, LPAREN, RPAREN | e5579e1c, 71ed5413 | 7a1c8923 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Ra...` |
| 7 | comment→string | 5 (5) | COMMENT | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named {...` |
| 8 | number→string | 5 (5) | INT | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named {...` |
| 9 | plain→number | 3 (4) | DOT | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f | bc55fc67 | `drop(nested.0.1)` |
| 10 | comment→keyword | 3 (3) | BLOCK_COMMENT | e5579e1c, 71ed5413 | 7a1c8923 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| 11 | comment→string | 3 (3) | BLOCK_COMMENT | e5579e1c, 71ed5413 | 7a1c8923 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| 12 | number→comment | 3 (3) | INT | e5579e1c, 71ed5413 | 7a1c8923 | `plant c = 3 + #[ ⏎ ]# 4` |
| 13 | string→number | 2 (2) | STRING | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |

<details><summary>All reduced programs</summary>

| token | ref→got | cases | present in | fixed by | program |
|---|---|---|---|---|---|
| PLANT | keyword→plain | 6 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f, bc55fc67 | **open** | `seed ./models/plant as plants ⏎ for p in bed.plants { ⏎ }` |
| PLANT | keyword→plain | 6 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f, bc55fc67 | **open** | `seed ./plant { Plant, Season } ⏎ tree Bed { ⏎     branch tallest() -> Plant? { ⏎         if len(self.plants...` |
| ROOT | keyword→plain | 6 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f, bc55fc67 | **open** | `plant root branch tree trait kind seed` |
| TREE | keyword→plain | 6 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f, bc55fc67 | **open** | `plant root branch tree trait kind seed` |
| KIND | keyword→plain | 6 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f, bc55fc67 | **open** | `plant root branch tree trait kind seed` |
| PLANT | keyword→plain | 5 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f, bc55fc67 | **open** | `seed ./models/plant { Plant, Season, season_name } ⏎ branch test_season_names() { ⏎ } ⏎ branch test_an_empt...` |
| DOT | plain→number | 2 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f | bc55fc67 | `drop(nested.0.1)` |
| BLOCK_COMMENT | comment→keyword | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→string | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→plain | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→plain | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| BLOCK_COMMENT | comment→string | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| IDENT | plain→comment | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| LPAREN | plain→comment | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| DOT | plain→comment | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| RPAREN | plain→comment | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| COMMA | plain→comment | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| BLOCK_COMMENT | comment→keyword | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ ⏎   exactly   as written. ⏎ ]# ⏎ branch first() -> int { ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over two lines ]#` |
| BLOCK_COMMENT | comment→plain | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ }` |
| BLOCK_COMMENT | comment→plain | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over ...` |
| INT | number→comment | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant d = #[ inside ]# 4` |
| BLOCK_COMMENT | comment→plain | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→string | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→keyword | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| INT | number→comment | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `plant a = #[ in the middle ]# 1` |
| BLOCK_COMMENT | comment→plain | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `plant b = 2 #[ after the code, ⏎    onto the next line ]#` |
| BLOCK_COMMENT | comment→plain | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `plant c = 3 + #[ ⏎ ]# 4` |
| INT | number→comment | 1 | e5579e1c, 71ed5413 | 7a1c8923 | `plant c = 3 + #[ ⏎ ]# 4` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→number | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bran...` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant raw_block = r""" ⏎     """ ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ }` |
| TREE | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ tre...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ tre...` |
| COLON | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ tre...` |
| COMMENT | comment→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ ###...` |
| BRANCH | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bra...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bra...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bra...` |
| COLON | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bra...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bra...` |
| ARROW | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bra...` |
| COMMENT | comment→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| FOR | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IN | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| INT | number→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| DOT_DOT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| WHILE | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| GREATER | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| INT | number→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| PLANT | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| EQ | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| MATCH | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| PLANT | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| EQ | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| MATCH | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COMMENT | comment→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| TRY | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| CATCH | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COLON | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| FINALLY | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| COMMENT | comment→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| PLANT | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| EQ | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| INT | number→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IS | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COMMA | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| INT | number→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| GOOD | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| AS | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| PLANT | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| EQ | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| DOT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| QUESTION_DOT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| QUESTION_QUESTION | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COMMENT | comment→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| PLANT | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| EQ | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| SPAWN | keyword→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COLON | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| FAT_ARROW | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| STAR | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| INT | number→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| IDENT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| DOT | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COMMA | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COMMA | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COMMA | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| LPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| COMMA | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎ } ⏎ tree Node : Named { ⏎     ret...` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `r"plain \n {x} \u{41}" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `r"""quotes " and "" inside""" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `r""" ⏎     """` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `r""" ⏎     """ ⏎ r""` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| STRING | string→number | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| STRING | string→plain | 1 | e5579e1c, 71ed5413, 7a1c8923 | e22c5f10 | `drop(r"{name} stays {name}") ⏎ plant block = r""" ⏎     """` |
| DOT | plain→number | 1 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f | bc55fc67 | `drop(pair.0, pair?.1, nested.0.1)` |
| DOT | plain→number | 1 | e5579e1c, 71ed5413, 7a1c8923, e22c5f10, 8a91063f | bc55fc67 | `drop(nested.1.1[0])` |

</details>

## hljs

98 reduced programs in 15 clusters (same lifetime, same class pair); versions: 6785c406, 967261ef, 6177bdeb, 8206c863, f36916c7, eab05a38

| cluster | ref→got | programs (cases) | tokens | present in | fixed by | shortest program |
|---|---|---|---|---|---|---|
| 1 | plain→string | 35 (37) | COMMA, EQ, EQ_EQ, IDENT, LPAREN, PLUS ... | 6785c406, 967261ef | 6177bdeb | `drop("{1:{w}}")` |
| 2 | string→plain | 12 (12) | STRING | 6785c406, 967261ef | 6177bdeb | `r""" ⏎     """` |
| 3 | plain→string | 9 (9) | EQ, IDENT, PLUS | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this clos...` |
| 4 | comment→string | 6 (6) | BLOCK_COMMENT | 6785c406 | 967261ef | `#[ ⏎ drop("commented out") ⏎ ]#` |
| 5 | number→string | 6 (6) | FLOAT, INT | 6785c406, 967261ef | 6177bdeb | `drop("{1.5:.{2.0}}")` |
| 6 | comment→plain | 5 (5) | BLOCK_COMMENT | 6785c406 | 967261ef | `#[ ⏎ drop("commented out") ⏎ ]#` |
| 7 | plain→comment | 5 (5) | COMMA, DOT, IDENT, LPAREN, RPAREN | 6785c406 | 967261ef | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Ra...` |
| 8 | number→string | 3 (4) | INT | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this clos...` |
| 9 | plain→number | 3 (4) | DOT | 6785c406, 967261ef, 6177bdeb, 8206c863 | f36916c7 | `drop(nested.0.1)` |
| 10 | keyword→string | 4 (4) | PLANT | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this clos...` |
| 11 | comment→keyword | 3 (3) | BLOCK_COMMENT | 6785c406 | 967261ef | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| 12 | keyword→string | 3 (3) | PLANT | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| 13 | string→number | 2 (2) | STRING | 6785c406, 967261ef | 6177bdeb | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| 14 | number→comment | 1 (1) | INT | 6785c406 | 967261ef | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant d = #[ inside ]# 4` |
| 15 | string→comment | 1 (1) | STRING | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this clos...` |

<details><summary>All reduced programs</summary>

| token | ref→got | cases | present in | fixed by | program |
|---|---|---|---|---|---|
| INT | number→string | 2 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| LPAREN | plain→string | 2 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(doc)` |
| RPAREN | plain→string | 2 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(doc)` |
| DOT | plain→number | 2 | 6785c406, 967261ef, 6177bdeb, 8206c863 | f36916c7 | `drop(nested.0.1)` |
| BLOCK_COMMENT | comment→keyword | 1 | 6785c406 | 967261ef | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→string | 1 | 6785c406 | 967261ef | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→plain | 1 | 6785c406 | 967261ef | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→plain | 1 | 6785c406 | 967261ef | `#[ ⏎ drop("commented out") ⏎ ]#` |
| BLOCK_COMMENT | comment→string | 1 | 6785c406 | 967261ef | `#[ ⏎ drop("commented out") ⏎ ]#` |
| IDENT | plain→comment | 1 | 6785c406 | 967261ef | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| LPAREN | plain→comment | 1 | 6785c406 | 967261ef | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| DOT | plain→comment | 1 | 6785c406 | 967261ef | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| RPAREN | plain→comment | 1 | 6785c406 | 967261ef | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| COMMA | plain→comment | 1 | 6785c406 | 967261ef | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| BLOCK_COMMENT | comment→keyword | 1 | 6785c406 | 967261ef | `#[ ⏎   exactly   as written. ⏎ ]# ⏎ branch first() -> int { ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over two lines ]#` |
| BLOCK_COMMENT | comment→plain | 1 | 6785c406 | 967261ef | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ }` |
| BLOCK_COMMENT | comment→plain | 1 | 6785c406 | 967261ef | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over ...` |
| INT | number→comment | 1 | 6785c406 | 967261ef | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant d = #[ inside ]# 4` |
| BLOCK_COMMENT | comment→plain | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→keyword | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| PLANT | keyword→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| IDENT | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| EQ | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| INT | number→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| PLANT | keyword→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| IDENT | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| EQ | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| PLANT | keyword→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| IDENT | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| EQ | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| INT | number→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| PLUS | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| PLANT | keyword→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| IDENT | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| EQ | plain→string | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| STRING | string→comment | 1 | 6785c406 | 967261ef | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STAR | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| INT | number→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→number | 1 | 6785c406, 967261ef | 6177bdeb | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| PLANT | keyword→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant folder = r"C:\plum\" ⏎ plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     ...` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant folder = r"C:\plum\" ⏎ plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     ...` |
| EQ | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant folder = r"C:\plum\" ⏎ plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     ...` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bran...` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `plant raw_block = r""" ⏎     """ ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ }` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| PLUS | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| INT | number→string | 1 | 6785c406, 967261ef | 6177bdeb | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `r"plain \n {x} \u{41}" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `r"""quotes " and "" inside""" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `r""" ⏎     """` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `r""" ⏎     """ ⏎ r""` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("{1:{fill}<5}")` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("{1:5.2{w}}")` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("{1:{w}{w}}")` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("{3.5:.{digits}}")` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("{1:{w}}")` |
| FLOAT | number→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("{1.5:.{2.0}}")` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("[{"plum":<{width}}]")` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| PLUS | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| INT | number→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| INT | number→string | 1 | 6785c406, 967261ef | 6177bdeb | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| STAR | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| INT | number→string | 1 | 6785c406, 967261ef | 6177bdeb | `for digits in 0..4 { ⏎ } ⏎ drop("{"text":.{2}}\|")` |
| IDENT | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| LPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"\d+\.\d*{2,3}")` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"\d+\.\d*{2,3}")` |
| STRING | string→number | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"\d+\.\d*{2,3}")` |
| LPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"{name} stays {name}")` |
| STRING | string→plain | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"{name} stays {name}") ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"{name} stays {name}")` |
| PLANT | keyword→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ plant doc = r"""{"name": "plum", "tags": ["a", "b"]}"""` |
| EQ | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ plant doc = r"""{"name": "plum", "tags": ["a", "b"]}"""` |
| LPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(len(r"\n"), len("\n"))` |
| RPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(len(r"\n"), len("\n"))` |
| COMMA | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(len(r"\n"), len("\n"))` |
| LPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"" == "")` |
| EQ_EQ | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"" == "")` |
| RPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"" == "")` |
| PLANT | keyword→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| EQ | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| LPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"a" + "\t" + r"\t")` |
| PLUS | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"a" + "\t" + r"\t")` |
| RPAREN | plain→string | 1 | 6785c406, 967261ef | 6177bdeb | `drop(r"C:\Users\plum\") ⏎ drop(r"a" + "\t" + r"\t")` |
| DOT | plain→number | 1 | 6785c406, 967261ef, 6177bdeb, 8206c863 | f36916c7 | `drop(pair.0, pair?.1, nested.0.1)` |
| DOT | plain→number | 1 | 6785c406, 967261ef, 6177bdeb, 8206c863 | f36916c7 | `drop(nested.1.1[0])` |

</details>

## sublime

40 reduced programs in 5 clusters (same lifetime, same class pair); versions: 1f92ae4c, 08110cbb, c767153d, 022edf85

| cluster | ref→got | programs (cases) | tokens | present in | fixed by | shortest program |
|---|---|---|---|---|---|---|
| 1 | string→plain | 25 (25) | FORMAT, FORMAT_HEAD, STRING | 1f92ae4c | 08110cbb | `r""" ⏎     """` |
| 2 | string→error | 6 (6) | STRING | 1f92ae4c | 08110cbb | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| 3 | string→number | 5 (5) | FORMAT, FORMAT_HEAD, STRING | 1f92ae4c | 08110cbb | `drop("{1:5.2{w}}")` |
| 4 | plain→number | 3 (4) | DOT | 1f92ae4c, 08110cbb, c767153d | 022edf85 | `drop(nested.0.1)` |
| 5 | plain→string | 1 (1) | RPAREN | 1f92ae4c | 08110cbb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |

<details><summary>All reduced programs</summary>

| token | ref→got | cases | present in | fixed by | program |
|---|---|---|---|---|---|
| DOT | plain→number | 2 | 1f92ae4c, 08110cbb, c767153d | 022edf85 | `drop(nested.0.1)` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| FORMAT | string→plain | 1 | 1f92ae4c | 08110cbb | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→error | 1 | 1f92ae4c | 08110cbb | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→number | 1 | 1f92ae4c | 08110cbb | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| STRING | string→error | 1 | 1f92ae4c | 08110cbb | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bran...` |
| STRING | string→error | 1 | 1f92ae4c | 08110cbb | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bran...` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `plant raw_block = r""" ⏎     """ ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ }` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| STRING | string→error | 1 | 1f92ae4c | 08110cbb | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `r"plain \n {x} \u{41}" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `r"""quotes " and "" inside""" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `r""" ⏎     """` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `r""" ⏎     """ ⏎ r""` |
| FORMAT | string→plain | 1 | 1f92ae4c | 08110cbb | `drop("{1:{fill}<5}")` |
| FORMAT | string→number | 1 | 1f92ae4c | 08110cbb | `drop("{1:{fill}<5}")` |
| FORMAT_HEAD | string→number | 1 | 1f92ae4c | 08110cbb | `drop("{1:5.2{w}}")` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `drop("{3.5:.{digits}}")` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `drop("{1.5:.{2.0}}")` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `drop("[{"plum":<{width}}]")` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| FORMAT | string→plain | 1 | 1f92ae4c | 08110cbb | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `for digits in 0..4 { ⏎ } ⏎ drop("{"text":.{2}}\|")` |
| FORMAT | string→plain | 1 | 1f92ae4c | 08110cbb | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| FORMAT_HEAD | string→number | 1 | 1f92ae4c | 08110cbb | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| FORMAT_HEAD | string→plain | 1 | 1f92ae4c | 08110cbb | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| STRING | string→error | 1 | 1f92ae4c | 08110cbb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | 1f92ae4c | 08110cbb | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| STRING | string→error | 1 | 1f92ae4c | 08110cbb | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| STRING | string→number | 1 | 1f92ae4c | 08110cbb | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| STRING | string→plain | 1 | 1f92ae4c | 08110cbb | `drop(r"{name} stays {name}") ⏎ plant block = r""" ⏎     """` |
| DOT | plain→number | 1 | 1f92ae4c, 08110cbb, c767153d | 022edf85 | `drop(pair.0, pair?.1, nested.0.1)` |
| DOT | plain→number | 1 | 1f92ae4c, 08110cbb, c767153d | 022edf85 | `drop(nested.1.1[0])` |

</details>

## zed

174 reduced programs in 23 clusters (same lifetime, same class pair); versions: d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971

| cluster | ref→got | programs (cases) | tokens | present in | fixed by | shortest program |
|---|---|---|---|---|---|---|
| 1 | keyword→plain | 22 (107) | BAD, BRANCH, BREAK, CATCH, ELSE, FINALLY ... | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `good bad true false none` |
| 2 | plain→string | 27 (27) | COLON, COMMA, EQ, EQ_EQ, IDENT, LPAREN ... | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("{1:{w}}")` |
| 3 | keyword→plain | 25 (25) | BRANCH, CATCH, FINALLY, GOOD, KIND, MATCH ... | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop(r"\d+\.\d*{2,3}") ⏎ plant doc = r"""{"name": "plum", "tags": ["a", "b"]}"""` |
| 4 | string→plain | 19 (19) | STRING, STRING_MID, STRING_TAIL | d0d61c50, d073fd84, 90a16273 | 0129a203 | `r""" ⏎     """` |
| 5 | number→plain | 14 (14) | FLOAT, INT | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ coun...` |
| 6 | keyword→plain | 7 (8) | BRANCH, PLANT | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `while plant w = first_word("") { ⏎ }` |
| 7 | comment→plain | 8 (8) | COMMENT, DOC_COMMENT | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trai...` |
| 8 | comment→plain | 7 (7) | BLOCK_COMMENT | d0d61c50, d073fd84 | 90a16273 | `plant c = 3 + #[ ⏎ ]# 4` |
| 9 | keyword→plain | 7 (7) | THROW | d0d61c50, d073fd84, 90a16273, 0129a203 | a38ae5b9 | `branch need(x: int?) -> int { ⏎     plant v = x ?? throw 404 ⏎ }` |
| 10 | number→string | 6 (6) | FLOAT, INT | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("{1.5:.{2.0}}")` |
| 11 | plain→comment | 5 (5) | COMMA, DOT, IDENT, LPAREN, RPAREN | d0d61c50, d073fd84 | 90a16273 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Ra...` |
| 12 | plain→number | 3 (4) | DOT | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `drop(nested.0.1)` |
| 13 | keyword→plain | 4 (4) | ELSE, GOOD, PLANT | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `match pair { (1, s) => s, else => "" }` |
| 14 | comment→string | 3 (3) | BLOCK_COMMENT | d0d61c50, d073fd84 | 90a16273 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| 15 | comment→keyword | 3 (3) | BLOCK_COMMENT | d0d61c50, d073fd84 | 90a16273 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| 16 | number→comment | 3 (3) | INT | d0d61c50, d073fd84 | 90a16273 | `plant c = 3 + #[ ⏎ ]# 4` |
| 17 | keyword→plain | 1 (2) | NONE | ae330dc5, 8dad1971 | **open** | `plant (name, 0) = (1, 2) ⏎ plant f: () = none ⏎ (pair.0, pair.1) = (3, 4)` |
| 18 | keyword→plain | 2 (2) | PLANT, TREE | d0d61c50, d073fd84 | 90a16273 | `plant a = #[ in the middle ]# 1 ⏎ plant b = 2 #[ after the code, ⏎ ]# 4` |
| 19 | string→number | 2 (2) | STRING | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| 20 | keyword→string | 2 (2) | PLANT | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ plant block = r""" ⏎     """` |
| 21 | string→plain | 2 (2) | STRING | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `foreign "" { ⏎ }` |
| 22 | string→comment | 1 (1) | STRING | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ }...` |
| 23 | string→number | 1 (1) | STRING | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ } ⏎ foreign "libm.so....` |

<details><summary>All reduced programs</summary>

| token | ref→got | cases | present in | fixed by | program |
|---|---|---|---|---|---|
| ROOT | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `plant root branch tree trait kind seed` |
| BRANCH | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `plant root branch tree trait kind seed` |
| GOOD | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `plant root branch tree trait kind seed ⏎ good bad true false none` |
| BAD | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `good bad true false none` |
| ELSE | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `if else match for in while break continue return` |
| FOR | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `if else match for in while break continue return` |
| WHILE | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `if else match for in while break continue return` |
| BREAK | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `if else match for in while break continue return` |
| CATCH | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `and or not is as self super throw try catch finally spawn weak` |
| FINALLY | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `and or not is as self super throw try catch finally spawn weak` |
| WEAK | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `and or not is as self super throw try catch finally spawn weak` |
| KIND | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `tree T { ⏎     kind: int ⏎ }` |
| PLANT | keyword→plain | 7 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `try { ⏎ } ⏎ tree T { ⏎     plant x = 1 ⏎ }` |
| GOOD | keyword→plain | 4 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `(Red, good) => Light.Green ⏎ branch withint(t: (int, bool)) -> int => match t { ⏎     match (a, b) { ⏎     ...` |
| PLANT | keyword→plain | 3 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `plant empty = () ⏎ plant one = (5,)` |
| TREE | keyword→plain | 2 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `kind Shape { ⏎ tree Node : Named { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| DOT | plain→number | 2 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `drop(nested.0.1)` |
| PLANT | keyword→plain | 2 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `while plant x = n { ⏎ } ⏎ while plant y = len("abc") { ⏎ }` |
| GOOD | keyword→plain | 2 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `(Green, good) => 2 ⏎ branch d(t: (Shape, (bool, int))) -> int => match t { ⏎ }` |
| NONE | keyword→plain | 2 | ae330dc5, 8dad1971 | **open** | `plant (name, 0) = (1, 2) ⏎ plant f: () = none ⏎ (pair.0, pair.1) = (3, 4)` |
| BLOCK_COMMENT | comment→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→string | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| BLOCK_COMMENT | comment→keyword | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ A block comment spans lines, ⏎    and "strings", plant and # mean nothing in it ]#` |
| SEED | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `and "strings", plant and # mean nothing in it ]# ⏎ seed math` |
| BLOCK_COMMENT | comment→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| BLOCK_COMMENT | comment→string | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ ⏎ drop("commented out") ⏎ ]#` |
| IDENT | plain→comment | 1 | d0d61c50, d073fd84 | 90a16273 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| LPAREN | plain→comment | 1 | d0d61c50, d073fd84 | 90a16273 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| DOT | plain→comment | 1 | d0d61c50, d073fd84 | 90a16273 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| RPAREN | plain→comment | 1 | d0d61c50, d073fd84 | 90a16273 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| COMMA | plain→comment | 1 | d0d61c50, d073fd84 | 90a16273 | `kind Weather { ⏎ } ⏎ drop(Bed(2).plants(), #[ an argument ]# water(Weather.Sun), water(Weather.Rain))` |
| BLOCK_COMMENT | comment→keyword | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ ⏎   exactly   as written. ⏎ ]# ⏎ branch first() -> int { ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over two lines ]#` |
| BLOCK_COMMENT | comment→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ }` |
| BLOCK_COMMENT | comment→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant b = 2 #[ trailing, ⏎ over ...` |
| INT | number→comment | 1 | d0d61c50, d073fd84 | 90a16273 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant d = #[ inside ]# 4` |
| TREE | keyword→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `branch first() -> int { ⏎         #[ indented ⏎       differently ]# ⏎ } ⏎ plant d = #[ inside ]# 4 ⏎ tree ...` |
| BLOCK_COMMENT | comment→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→string | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| BLOCK_COMMENT | comment→keyword | 1 | d0d61c50, d073fd84 | 90a16273 | `#[ several ⏎    lines #[ nested ⏎    #[ twice ]# ]# ⏎    "strings" mean nothing in one: this closes it, quo...` |
| INT | number→comment | 1 | d0d61c50, d073fd84 | 90a16273 | `plant a = #[ in the middle ]# 1` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `plant a = #[ in the middle ]# 1 ⏎ plant b = 2 #[ after the code, ⏎ ]# 4` |
| BLOCK_COMMENT | comment→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `plant b = 2 #[ after the code, ⏎    onto the next line ]#` |
| BLOCK_COMMENT | comment→plain | 1 | d0d61c50, d073fd84 | 90a16273 | `plant c = 3 + #[ ⏎ ]# 4` |
| INT | number→comment | 1 | d0d61c50, d073fd84 | 90a16273 | `plant c = 3 + #[ ⏎ ]# 4` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STRING_MID | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STAR | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| INT | number→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→number | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→comment | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ bran...` |
| PLANT | keyword→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| EQ | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| COMMENT | comment→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ # Operators ⏎ ...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ plant math_ops...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ plant math_ops...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count += 1 ⏎ k...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count -= 1 ⏎ k...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count *= 2 ⏎ k...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count //= 2 ⏎ ...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count %= 7 ⏎ k...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count **= 2 ⏎ ...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count &= 255 ⏎...` |
| INT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ count \|= 1 ⏎ ...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| FLOAT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| FLOAT | number→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ total /= 2.0 ⏎...` |
| COMMENT | comment→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ # Kinds, trait...` |
| KIND | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     \n stays, {braces} s...` |
| TRAIT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `kind Shape { ⏎ trait Named { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| BRANCH | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     branch name() -> str ⏎     re...` |
| BRANCH | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     branch shout() -> str => self...` |
| DOC_COMMENT | comment→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| COLON | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     value: int ⏎ } ⏎ branch area(...` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     value: int ⏎ } ⏎ branch area(...` |
| NONE | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| BRANCH | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     branch name() -> str => "leaf...` |
| COMMENT | comment→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| BRANCH | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `kind Shape { ⏎ branch area(s: Shape) -> float { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| RETURN | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `kind Shape { ⏎     return match s { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| COMMENT | comment→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| FOR | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5, 8dad1971 | **open** | `kind Shape { ⏎ for i in 0..3 { ⏎     } ⏎ } ⏎ plant label = match count { ⏎ }` |
| WHILE | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| MATCH | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| MATCH | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| COMMENT | comment→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| TRY | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| THROW | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| CATCH | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| FINALLY | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| COMMENT | comment→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| GOOD | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| COMMENT | comment→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ } ...` |
| SPAWN | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ plant raw_block = r""" ⏎     """ ⏎ trait Named { ...` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| PLUS | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| INT | number→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `r"plain \n {x} \u{41}" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `r"""quotes " and "" inside""" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `r""" ⏎     """` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `r""" ⏎     """ ⏎ bar"x" ⏎ r""` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("{1:{fill}<5}")` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("{1:5.2{w}}")` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("{1:{w}{w}}")` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("{3.5:.{digits}}")` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("{1:{w}}")` |
| FLOAT | number→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("{1.5:.{2.0}}")` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("[{"plum":<{width}}]")` |
| STRING_TAIL | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("[{"plum":<{width}}]")` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| STRING_MID | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| PLUS | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| INT | number→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| STRING_TAIL | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| IDENT | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| INT | number→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| STAR | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| INT | number→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `for digits in 0..4 { ⏎ } ⏎ drop("{"text":.{2}}\|")` |
| STRING_TAIL | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `for digits in 0..4 { ⏎ } ⏎ drop("{"text":.{2}}\|")` |
| STRING_MID | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| STRING_TAIL | string→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `for digits in 0..4 { ⏎ } ⏎ drop("{255:{width}x}\|{255:0>{width}b}\|")` |
| STRING | string→number | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop(r"\d+\.\d*{2,3}") ⏎ plant block = r""" ⏎     """` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `drop(r"\d+\.\d*{2,3}") ⏎ plant doc = r"""{"name": "plum", "tags": ["a", "b"]}"""` |
| LPAREN | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(doc) ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(doc) ⏎ plant block = r""" ⏎     """` |
| LPAREN | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(len(r"\n"), len("\n")) ⏎ plant block = r""" ...` |
| RPAREN | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(len(r"\n"), len("\n")) ⏎ plant block = r""" ...` |
| COMMA | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(len(r"\n"), len("\n")) ⏎ plant block = r""" ...` |
| LPAREN | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(r"" == "") ⏎ plant block = r""" ⏎     """` |
| EQ_EQ | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(r"" == "") ⏎ plant block = r""" ⏎     """` |
| RPAREN | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ drop(r"" == "") ⏎ plant block = r""" ⏎     """` |
| PLANT | keyword→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ plant block = r""" ⏎     """` |
| EQ | plain→string | 1 | d0d61c50, d073fd84, 90a16273 | 0129a203 | `plant doc = r"""{"name": "plum", "tags": ["a", "b"]}""" ⏎ plant block = r""" ⏎     """` |
| THROW | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203 | a38ae5b9 | `plant poem = """ ⏎     """ ⏎ for i in 0..3 { ⏎     if i == 1 { ⏎     } ⏎ } ⏎ branch must(x: int?) -> int =>...` |
| THROW | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203 | a38ae5b9 | `plant t = self.peek() ?? throw CalcError("unexpected end")` |
| THROW | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203 | a38ae5b9 | `branch show(text: str) { ⏎     show(name ?? throw ValueError("no name")) ⏎     try { ⏎     } ⏎ }` |
| THROW | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203 | a38ae5b9 | `branch show(text: str) { ⏎     try { ⏎     } ⏎ } ⏎ plant total = m.get("a") ?? throw KeyError("a")` |
| THROW | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203 | a38ae5b9 | `branch need(x: int?) -> int { ⏎     plant v = x ?? throw 404 ⏎ }` |
| THROW | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203 | a38ae5b9 | `branch apply(op: str, a: float, b: float) -> float => match op { ⏎ } ⏎ branch lookup(m: map[str, float], ke...` |
| THROW | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203 | a38ae5b9 | `plant v: int = throw ValueError("no") ⏎ branch stop() -> int { ⏎ }` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `plant g: (int) -> (int, int) = (n) => (n, n) ⏎ plant (a, (b, _)) = (1, (2, 3))` |
| DOT | plain→number | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `drop(pair.0, pair?.1, nested.0.1)` |
| ELSE | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `match pair { (1, s) => s, else => "" }` |
| DOT | plain→number | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `drop(nested.1.1[0])` |
| ELSE | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `match t { ⏎     (x, y, z) => drop(x) ⏎     else => drop(0) ⏎ }` |
| GOOD | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9 | ae330dc5 | `for item in [(Shape.Circle(1.0), "a"), (Shape.Square(2.0), "b"), (Shape.Circle(3.0), "z")] { ⏎     plant te...` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `branch take() -> int? { ⏎ while plant n = take() { ⏎     } ⏎ }` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `while plant line = ask() { ⏎ } ⏎ while plant now = at { ⏎     if now == 1 { ⏎     } ⏎ }` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `while plant now = at { ⏎     if now == 1 { ⏎     } ⏎ }` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `foreign "" { ⏎ }` |
| BRANCH | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ }` |
| STRING | string→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ } ⏎ foreign "libm.so.6" { ⏎ }` |
| STRING | string→number | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `foreign "lib{1}" { ⏎ } ⏎ foreign "" { ⏎     branch tan(x: float) -> float ⏎ } ⏎ foreign "libm.so.6" { ⏎ }` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `while plant w = first_word("") { ⏎ }` |
| PLANT | keyword→plain | 1 | d0d61c50, d073fd84, 90a16273, 0129a203, a38ae5b9, ae330dc5 | 8dad1971 | `while plant next = tasks.peek() { ⏎ } ⏎ for i in 0..200 { ⏎ }` |

</details>

## emacs

385 reduced programs in 10 clusters (same lifetime, same class pair); versions: 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a

| cluster | ref→got | programs (cases) | tokens | present in | fixed by | shortest program |
|---|---|---|---|---|---|---|
| 1 | plain→string | 290 (809) | COLON, COMMA, DOT, DOT_DOT, EQ_EQ, FAT_ARROW ... | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `parts.push("{i % 10}")` |
| 2 | keyword→string | 32 (118) | BAD, ELSE, GOOD, IF, NONE, SELF | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{"abcdef":.3}\|{"hé":>4}\|{good}\|{none}")` |
| 3 | number→string | 27 (102) | FLOAT, INT | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{1.5}")` |
| 4 | keyword→plain | 4 (24) | ROOT, SEED, TRAIT, TREE | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `plant root branch tree trait kind seed` |
| 5 | string→plain | 12 (12) | STRING | 19294fdc, 4cede324 | 4c71ec1b | `r""" ⏎     """` |
| 6 | plain→string | 7 (7) | DOT, IDENT, LPAREN, RPAREN | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `"outer {"inner {deep}"} done"` |
| 7 | plain→string | 6 (6) | COMMA, EQ, EQ_EQ, PLUS | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ drop(r"" == "")` |
| 8 | plain→number | 3 (4) | DOT | 19294fdc, 4cede324, 4c71ec1b, 69e771cc | cee7bd0a | `drop(nested.0.1)` |
| 9 | keyword→string | 3 (3) | PLANT | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| 10 | string→number | 1 (1) | STRING | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ drop(r"\d+\.\d*{2,3}")` |

<details><summary>All reduced programs</summary>

| token | ref→got | cases | present in | fixed by | program |
|---|---|---|---|---|---|
| ROOT | keyword→plain | 6 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `plant root branch tree trait kind seed` |
| TREE | keyword→plain | 6 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `plant root branch tree trait kind seed` |
| TRAIT | keyword→plain | 6 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `plant root branch tree trait kind seed` |
| SEED | keyword→plain | 6 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `plant root branch tree trait kind seed` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Rect : Shape { ⏎     branch init(side: float) { ⏎     } ⏎     branch add(x: float) { ⏎     } ⏎ } ⏎ for...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Rect : Shape { ⏎     branch init(side: float) { ⏎     } ⏎     branch add(x: float) { ⏎     } ⏎ } ⏎ for...` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for round in 0..5 { ⏎         records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "score": (i *...` |
| PERCENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for round in 0..5 { ⏎         records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "score": (i *...` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for round in 0..5 { ⏎         records.push({"id": i, "name": "user{i}", "active": i % 3 == 0, "score": (i *...` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| LBRACKET | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| RBRACKET | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/hello/:name", (req) => http.text("Hello, {req.params["name"]}!")) ⏎ if len(args) > 0 { ⏎ }` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| MINUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| MINUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| STAR | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch serve(conn: Connection) { ⏎ } ⏎ spawn (() => { ⏎     for i in 0..count { ⏎     } ⏎ })() ⏎ for i in 0...` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..500000 { ⏎     plant line = "item {i}: {i * 2} ({i % 7:>3})" ⏎ }` |
| STAR | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..500000 { ⏎     plant line = "item {i}: {i * 2} ({i % 7:>3})" ⏎ }` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..500000 { ⏎     plant line = "item {i}: {i * 2} ({i % 7:>3})" ⏎ }` |
| PERCENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..500000 { ⏎     plant line = "item {i}: {i * 2} ({i % 7:>3})" ⏎ }` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `text += "row {i},{i * 3 % 101},{i % 7}\n" ⏎ for i in 0..200000 { ⏎ }` |
| STAR | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `text += "row {i},{i * 3 % 101},{i % 7}\n" ⏎ for i in 0..200000 { ⏎ }` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `text += "row {i},{i * 3 % 101},{i % 7}\n" ⏎ for i in 0..200000 { ⏎ }` |
| PERCENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `text += "row {i},{i * 3 % 101},{i % 7}\n" ⏎ for i in 0..200000 { ⏎ }` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..200000 { ⏎     pieces.push("{i % 1000}") ⏎ }` |
| PERCENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..200000 { ⏎     pieces.push("{i % 1000}") ⏎ }` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..200000 { ⏎     pieces.push("{i % 1000}") ⏎ }` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| IDENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| STAR | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree InsufficientFunds : Error { ⏎ } ⏎ tree Account { ⏎     branch deposit(amount: float) { ⏎         if am...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for path in paths { ⏎     try { ⏎     } ⏎ } ⏎ drop("{len(paths) - failed} of {len(paths)} config files are ...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for path in paths { ⏎     try { ⏎     } ⏎ } ⏎ drop("{len(paths) - failed} of {len(paths)} config files are ...` |
| MINUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for path in paths { ⏎     try { ⏎     } ⏎ } ⏎ drop("{len(paths) - failed} of {len(paths)} config files are ...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant lines = ["{self.path}: {self.message}"] ⏎ tree Settings { ⏎ }` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant lines = ["{self.path}: {self.message}"] ⏎ tree Settings { ⏎ }` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎         return "{self.name} on {self.host}:{self.port}, de...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎         return "{self.name} on {self.host}:{self.port}, de...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎         self.problems.push("'...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎         self.problems.push("'...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎         self.problems.push("'...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎         self.problems.push("'...` |
| DOT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| IF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| EQ_EQ | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| LBRACE | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| RBRACE | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| ELSE | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Settings { ⏎     branch to_str() -> str { ⏎     } ⏎ } ⏎ tree _Fields { ⏎     branch need_int(key: str,...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `conn.write("{(line ?? "").upper()}\n") ⏎ for word in ["plum", "garden", "tree"] { ⏎ }` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `conn.write("{(line ?? "").upper()}\n") ⏎ for word in ["plum", "garden", "tree"] { ⏎ }` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `conn.write("{(line ?? "").upper()}\n") ⏎ for word in ["plum", "garden", "tree"] { ⏎ }` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for word in ["plum", "garden", "tree"] { ⏎     drop("client: sent {word}, got {client.read_line() ?? "nothi...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for word in ["plum", "garden", "tree"] { ⏎     drop("client: sent {word}, got {client.read_line() ?? "nothi...` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for word in ["plum", "garden", "tree"] { ⏎     drop("client: sent {word}, got {client.read_line() ?? "nothi...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch test_blooming_in_a_season() { ⏎     plant e = test.throws(() => { ⏎     }) ⏎     assert(e is IndexEr...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch test_blooming_in_a_season() { ⏎     plant e = test.throws(() => { ⏎     }) ⏎     assert(e is IndexEr...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| IF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| GREATER | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| LBRACE | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| RBRACE | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| ELSE | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for season in [plants.Season.Spring, plants.Season.Summer, plants.Season.Winter] { ⏎     drop("{plants.seas...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Plant { ⏎     branch grow(days: int) { ⏎     } ⏎     branch to_str() -> str => "{self.name} ({self.hei...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| LPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| RPAREN | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `kind Event { ⏎     for event in events { ⏎         match event { ⏎             Joined(id, name, outbox) => ...` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant store = Store(fs.temp_dir() + "/plum-notes-{math.random_int(0, 1000000000)}.json") ⏎ app.post("/notes...` |
| COMMA | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant store = Store(fs.temp_dir() + "/plum-notes-{math.random_int(0, 1000000000)}.json") ⏎ app.post("/notes...` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| INT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.post("/notes", (req) => { ⏎     if text == none { ⏎         if "{n.get("id").int() ?? 0}" == req.params...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch summary() -> str => "{self.name()}: area {self.area():.2}, perimeter {self.perimeter():.2}" ⏎ tree C...` |
| IF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| LBRACE | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| RBRACE | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| ELSE | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Task { ⏎     branch to_str() -> str => "[{if self.done { "x" } else { " " }}] {self.title}" ⏎     bran...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Task { ⏎     branch add(title: str) -> bool { ⏎         if self.tasks.any((t) => t == task) { ⏎       ...` |
| SELF | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `root SAMPLE = """ ⏎     """ ⏎ tree Entry { ⏎     branch compare(other: Entry) -> int { ⏎         if self.co...` |
| PLUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop(float(MAX - 1023), int(9.0e15), int("{EDGE + 1}"), "{LOW - 1:x}", "{EDGE + 1:>20}", "{MAX:b}") ⏎ try {...` |
| MINUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop(float(MAX - 1023), int(9.0e15), int("{EDGE + 1}"), "{LOW - 1:x}", "{EDGE + 1:>20}", "{MAX:b}") ⏎ try {...` |
| PLUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop(json.stringify([EDGE + 1, LOW - 1, MAX]), json.parse("{EDGE + 1}").int()) ⏎ try { ⏎ }` |
| COLON | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch outer(base: int) -> int { ⏎ } ⏎ drop(type_of(outer), "{(x: int) => x}")` |
| FAT_ARROW | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch outer(base: int) -> int { ⏎ } ⏎ drop(type_of(outer), "{(x: int) => x}")` |
| STAR | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 1..=3 { ⏎     for j in 1..=3 { ⏎         line = line + "{i * j} " ⏎     } ⏎ }` |
| FLOAT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{floats(1.0 / 0.0, 1.0 / 0.0)}]") ⏎ branch against_literals(i: int, x: float) -> str { ⏎ }` |
| SLASH | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{floats(1.0 / 0.0, 1.0 / 0.0)}]") ⏎ branch against_literals(i: int, x: float) -> str { ⏎ }` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/search", (req) => http.text("q={req.query.get("q") ?? "-"} page={req.query.get("page") ?? "1"}"))...` |
| PLUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `"sum: {a + b:>5} map: {m["key"]} nested: {"inner {x}"}"` |
| BAD | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch read_after() { ⏎     try { ⏎     } ⏎     try { ⏎         try { ⏎         } ⏎     } ⏎ } ⏎ tree Loud {...` |
| MINUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch read_after() { ⏎     try { ⏎     } ⏎     try { ⏎         try { ⏎         } ⏎     } ⏎ } ⏎ tree Loud {...` |
| STAR | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch read_after() { ⏎     try { ⏎     } ⏎     try { ⏎         try { ⏎         } ⏎     } ⏎ } ⏎ tree Loud {...` |
| PERCENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch read_after() { ⏎     try { ⏎     } ⏎     try { ⏎         try { ⏎         } ⏎     } ⏎ } ⏎ tree Loud {...` |
| EQ_EQ | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch read_after() { ⏎     try { ⏎     } ⏎     try { ⏎         try { ⏎         } ⏎     } ⏎ } ⏎ tree Loud {...` |
| PERCENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `words.add("w{i % 1000}")` |
| PERCENT | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `parts.push("{i % 10}")` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `conn.write("echo: {line ?? ""}\n") ⏎ spawn (() => { ⏎     while piece != none { ⏎     } ⏎ })()` |
| QUESTION_QUESTION | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `results.send("{c.read_line() ?? "?"} / {c.read_line() ?? "?"}") ⏎ spawn (() => { ⏎     while piece != none ...` |
| FLOAT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{3.7:x}")` |
| FLOAT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{3.14159:.2}\|{42:>6}\|{42:<6}\|{42:^6}\|{7:*^9}")` |
| MINUS | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{255:x} {255:X} {8:o} {5:b} {-255:x} {5:.2} {1234.5:e}")` |
| FLOAT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{255:x} {255:X} {8:o} {5:b} {-255:x} {5:.2} {1234.5:e}")` |
| GOOD | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{"abcdef":.3}\|{"hé":>4}\|{good}\|{none}")` |
| NONE | keyword→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{"abcdef":.3}\|{"hé":>4}\|{good}\|{none}")` |
| EQ_EQ | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{base64.encode(s)}] [{base64.encode_url(s)}] {base64.decode(base64.encode(s)) == s} {base64.decode_u...` |
| LBRACE | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{toml.stringify({:})}]") ⏎ for value in [json.parse("\{\"a\": null\}"), json.parse("[1]"), json.pars...` |
| COLON | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{toml.stringify({:})}]") ⏎ for value in [json.parse("\{\"a\": null\}"), json.parse("[1]"), json.pars...` |
| RBRACE | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{toml.stringify({:})}]") ⏎ for value in [json.parse("\{\"a\": null\}"), json.parse("[1]"), json.pars...` |
| STAR | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `line += "[{i}:{i * 1.5:.2}]" + "," + "{i % 2 == 0}"` |
| FLOAT | number→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `line += "[{i}:{i * 1.5:.2}]" + "," + "{i % 2 == 0}"` |
| EQ_EQ | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `line += "[{i}:{i * 1.5:.2}]" + "," + "{i % 2 == 0}"` |
| STAR | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `text += "row {i},{i * 3 % 101}\n" ⏎ for s in snapshots { ⏎     for i in 0..n { ⏎     } ⏎ }` |
| SLASH_SLASH | plain→string | 5 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Money { ⏎     branch to_str() -> str => "${self.cents // 100}.{self.cents % 100:02}" ⏎ }` |
| COMMA | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{floats(1.0 / 0.0, 1.0 / 0.0)}]") ⏎ branch against_literals(i: int, x: float) -> str { ⏎ }` |
| LBRACKET | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/users/:id/posts/:post", (req) => http.text("{req.params["id"]}/{req.params["post"]}")) ⏎ try { ⏎ ...` |
| RBRACKET | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/users/:id/posts/:post", (req) => http.text("{req.params["id"]}/{req.params["post"]}")) ⏎ try { ⏎ ...` |
| COMMA | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant dir = fs.temp_dir() + "/plum-http-{math.random_int(0, 1000000000)}" ⏎ try { ⏎ } ⏎ for name in fs.list...` |
| LBRACKET | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `"sum: {a + b:>5} map: {m["key"]} nested: {"inner {x}"}"` |
| RBRACKET | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `"sum: {a + b:>5} map: {m["key"]} nested: {"inner {x}"}"` |
| COMMA | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant dir = fs.temp_dir() + "/plum-fs-test-{math.random_int(0, 1000000000)}" ⏎ for path in [dir + "/missing...` |
| LBRACKET | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{path.join(no_parts)}]", "[{path.join([""])}]", path.join(["only"])) ⏎ if windows { ⏎ }` |
| RBRACKET | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{path.join(no_parts)}]", "[{path.join([""])}]", path.join(["only"])) ⏎ if windows { ⏎ }` |
| LBRACKET | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("wrong: {order[i]} vs {order[j]}") ⏎ plant versions = ["0.0.3", "0.0.4", "0.2.3", "0.2.9", "0.3.0", "1...` |
| RBRACKET | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("wrong: {order[i]} vs {order[j]}") ⏎ plant versions = ["0.0.3", "0.0.4", "0.2.3", "0.2.9", "0.3.0", "1...` |
| COMMA | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{ref} -> {url.join(base, ref)}") ⏎ try { ⏎ }` |
| PERCENT | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `line += "[{i}:{i * 1.5:.2}]" + "," + "{i % 2 == 0}"` |
| PLUS | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant chain = left + "-" + left + "{1 + 1}" + left` |
| PERCENT | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `text += "row {i},{i * 3 % 101}\n" ⏎ for s in snapshots { ⏎     for i in 0..n { ⏎     } ⏎ }` |
| PERCENT | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch build(n: int) -> str { ⏎         out = out + "é" + "{i % 10}" ⏎ }` |
| QUESTION_QUESTION | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `conn.write("echo: {line ?? ""}\n")` |
| QUESTION_QUESTION | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `spawn (() => { ⏎     while good { ⏎     } ⏎ })() ⏎ try { ⏎ } ⏎ spawn (() => { ⏎ })() ⏎ try { ⏎ } ⏎ spawn ((...` |
| PERCENT | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Money { ⏎     branch to_str() -> str => "${self.cents // 100}.{self.cents % 100:02}" ⏎ }` |
| PLUS | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{n} + {n} = {n + n}")` |
| FLOAT | number→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{1.5}")` |
| PLUS | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant c = match x { ⏎ } ⏎ plant e = "{x:<{x + 1}.{x}}"` |
| FLOAT | number→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{3.5:.{digits}}")` |
| FLOAT | number→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{1.5:.{2.0}}")` |
| STAR | plain→string | 4 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for digits in 0..4 { ⏎     drop("{pi:.{digits}}  {pi:>{width}.{digits}f}  {pi:*<{2 * width}.{digits}}") ⏎ }` |
| SELF | keyword→string | 3 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Request { ⏎     branch to_str() -> str => "{self.method} {self.path}" ⏎     branch handle(req: Request...` |
| LBRACKET | plain→string | 3 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| INT | number→string | 3 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| RBRACKET | plain→string | 3 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Request { ⏎     branch static(prefix: str, dir: str) { ⏎     } ⏎     branch handle(req: Request) -> Re...` |
| PLUS | plain→string | 3 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("\|{n:<{width}}\|{n:>{width + 2}}\|{n:^{width}}\|") ⏎ for digits in 0..4 { ⏎ }` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| DOT_DOT | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| IF | keyword→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| EQ_EQ | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| LBRACE | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| RBRACE | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| ELSE | keyword→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch origin(url: str) -> str { ⏎ } ⏎ branch fetch(rel: str) -> str? { ⏎     if base.starts_with("file://"...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch orchard_url() -> str { ⏎ branch index_path(name: str) -> str => "index/{name[0..2]}/{name}.json" ⏎  ...` |
| DOT_DOT | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch orchard_url() -> str { ⏎ branch index_path(name: str) -> str => "index/{name[0..2]}/{name}.json" ⏎  ...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch orchard_url() -> str { ⏎ branch index_path(name: str) -> str => "index/{name[0..2]}/{name}.json" ⏎  ...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| IF | keyword→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| EQ_EQ | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| LBRACE | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| RBRACE | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| ELSE | keyword→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| LBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| RBRACKET | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch parse_index(name: str, text: str) -> Index { ⏎     if doc == none { ⏎         if not pkg.is_version(...` |
| PLUS | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant greeting = "Hello, {name}! 2 + 2 = {2 + 2}" ⏎ plant label = match count { ⏎ } ⏎ for i, (name, size) i...` |
| LBRACE | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant label = match count { ⏎ } ⏎ for...` |
| COLON | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant label = match count { ⏎ } ⏎ for...` |
| RBRACE | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant label = match count { ⏎ } ⏎ for...` |
| PLUS | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ branch area(s: Shape)...` |
| STAR | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ branch area(s: Shape)...` |
| FAT_ARROW | plain→string | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch inside() -> str { ⏎     return "{r.check(3)} {r.check(-1)} {r.describe(2)} {apply(4)} {apply(4, (x) ...` |
| DOT | plain→number | 2 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc | cee7bd0a | `drop(nested.0.1)` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant greeting = "Hello, {name}! 2 + 2 = {2 + 2}" ⏎ branch area(s: Shape) -> float { ⏎     return match s {...` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ branch area(s: Shape) -> float { ⏎   ...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant greeting = "Hello, {name}! 2 + 2 = {2 + 2}" ⏎ plant raw_block = r""" ⏎     """ ⏎ kind Shape { ⏎ } ⏎ b...` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant raw_block = r""" ⏎     """ ⏎ ki...` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant raw_block = r""" ⏎     """ ⏎ ki...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant raw_block = r""" ⏎     """ ⏎ ki...` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant raw_block = r""" ⏎     """ ⏎ ki...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant raw_block = r""" ⏎     """ ⏎ ki...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant raw_block = r""" ⏎     """ ⏎ ki...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STAR | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width * 2}}" ⏎ kind Shape { ⏎ } ⏎ br...` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `plant pattern = r"^\d+(\.\d*)?{2,3} # not a comment" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch ...` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `plant folder = r"C:\plum\" ⏎ kind Shape { ⏎ } ⏎ tree Node : Named { ⏎ } ⏎ branch area(s: Shape) -> float { ...` |
| PLANT | keyword→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `plant folder = r"C:\plum\" ⏎ plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     ...` |
| EQ | plain→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `plant folder = r"C:\plum\" ⏎ plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     ...` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `plant folder = r"C:\plum\" ⏎ plant doc = r"""{"name": "plum", "path": "C:\plum\"}""" ⏎ trait Named { ⏎     ...` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `plant raw_block = r""" ⏎     """ ⏎ trait Named { ⏎     return match s { ⏎     } ⏎ }` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `plant c = match x { ⏎ } ⏎ plant d = r"raw \d {x}"` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `r"plain \n {x} \u{41}" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `r"""quotes " and "" inside""" ⏎ r""" ⏎     """` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `r""" ⏎     """` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `r""" ⏎     """ ⏎ r""` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ drop(r"\d+\.\d*{2,3}")` |
| STRING | string→number | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ drop(r"\d+\.\d*{2,3}")` |
| STRING | string→plain | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ drop(r"{name} stays {name}")` |
| PLANT | keyword→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ plant doc = r"""{"name": "plum", "tags": ["a", "b"]}"""` |
| EQ | plain→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ plant doc = r"""{"name": "plum", "tags": ["a", "b"]}"""` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ drop(len(r"\n"), len("\n"))` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ drop(r"" == "")` |
| PLANT | keyword→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| EQ | plain→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ plant block = r""" ⏎     """` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324 | 4c71ec1b | `drop(r"C:\Users\plum\") ⏎ drop(r"a" + "\t" + r"\t")` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant greeting = "Hello, {name}! 2 + 2 = {2 + 2}" ⏎ plant poem = """ ⏎     """ ⏎ kind Shape { ⏎     if i ==...` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant poem = """ ⏎     """ ⏎ kind Sha...` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant poem = """ ⏎     """ ⏎ kind Sha...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant poem = """ ⏎     """ ⏎ kind Sha...` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant poem = """ ⏎     """ ⏎ kind Sha...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant poem = """ ⏎     """ ⏎ kind Sha...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant poem = """ ⏎     """ ⏎ kind Sha...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant poem = """ ⏎     """ ⏎ plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width *...` |
| STAR | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant poem = """ ⏎     """ ⏎ plant sized = "{name:<{width}}\|{ratio:>{width}.{count + 2}f}\|{LIMIT:{width *...` |
| SELF | keyword→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Request { ⏎     branch to_str() -> str => "{self.method} {self.path}" ⏎ } ⏎ branch match_route(parts: ...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Request { ⏎     if not to_end { ⏎     } ⏎     while piece != none { ⏎         if name != "content-leng...` |
| INT | number→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Request { ⏎     if not to_end { ⏎     } ⏎     while piece != none { ⏎         if name != "content-leng...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Request { ⏎     if not to_end { ⏎     } ⏎     while piece != none { ⏎         if name != "content-leng...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant label = match count { ⏎ } ⏎ for...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant label = match count { ⏎ } ⏎ for...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant label = match count { ⏎ } ⏎ for...` |
| DOT | plain→number | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc | cee7bd0a | `drop(pair.0, pair?.1, nested.0.1)` |
| MINUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch inside() -> str { ⏎     return "{r.check(3)} {r.check(-1)} {r.describe(2)} {apply(4)} {apply(4, (x) ...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch inside() -> str { ⏎     return "{r.check(3)} {r.check(-1)} {r.describe(2)} {apply(4)} {apply(4, (x) ...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch inside() -> str { ⏎     return "{r.check(3)} {r.check(-1)} {r.describe(2)} {apply(4)} {apply(4, (x) ...` |
| DOT | plain→number | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc | cee7bd0a | `drop(nested.1.1[0])` |
| SELF | keyword→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree _Spec { ⏎     branch long() -> str => "--{self.name}" ⏎     branch option(name: str, help: str = "", s...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree _Spec { ⏎     branch placeholder() -> str => "<{self.name.upper().replace("-", "_")}>" ⏎     branch op...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree _Spec { ⏎     branch flag(name: str) -> bool { ⏎     } ⏎     branch get(name: str) -> str? { ⏎     } ⏎...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree _Spec { ⏎     branch flag(name: str) -> bool { ⏎     } ⏎     branch get(name: str) -> str? { ⏎     } ⏎...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `throw ValueError("{who}: day {day} isn't in {_MONTHS[month - 1]} {year}, which has {last} days") ⏎ tree Dat...` |
| MINUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `throw ValueError("{who}: day {day} isn't in {_MONTHS[month - 1]} {year}, which has {last} days") ⏎ tree Dat...` |
| INT | number→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `throw ValueError("{who}: day {day} isn't in {_MONTHS[month - 1]} {year}, which has {last} days") ⏎ tree Dat...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `throw ValueError("{who}: day {day} isn't in {_MONTHS[month - 1]} {year}, which has {last} days") ⏎ tree Dat...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch to_str() -> str => "{...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| SLASH_SLASH | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| PERCENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| PERCENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Date { ⏎     branch init(year: int, month: int, day: int) { ⏎     } ⏎     branch init(hour: int, minut...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Response { ⏎     branch headers_all(name: str) -> list[str] { ⏎     } ⏎         throw NetError("{url}:...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Response { ⏎     branch headers_all(name: str) -> list[str] { ⏎     } ⏎         throw NetError("{url}:...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch check_binary(r: Report, exe: str?) { ⏎     if path == "" { ⏎     } ⏎     if plant m = install.manage...` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| DOT_DOT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| LBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| RBRACKET | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| IF | keyword→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| ELSE | keyword→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| QUESTION_QUESTION | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| QUESTION_QUESTION | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| COMMA | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Sources { ⏎     for name, table in manifest.get("registries").map() ?? {:} { ⏎         for p in table....` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `return "{inner("abc") + n}" ⏎ match fact(1) { ⏎ }` |
| PERCENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch step(q: deque[int], i: int) -> deque[int] { ⏎ } ⏎ branch tally(c: counter[str], i: int) -> counter[s...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `return "{count + 1} items" ⏎ if none != a { ⏎ } ⏎ if a is int { ⏎ }` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{null_price == none} {null_price?.is_null()}")` |
| NONE | keyword→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{null_price == none} {null_price?.is_null()}")` |
| QUESTION_DOT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{null_price == none} {null_price?.is_null()}")` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{e.primary() == sqlite.READONLY}: {e.message}") ⏎ try { ⏎ } ⏎ try { ⏎ }` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{e.primary() == sqlite.BUSY}: {e.message}") ⏎ try { ⏎ } ⏎ for name in fs.list(dir) { ⏎ }` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `try { ⏎     drop("{e.code == sqlite.NOTADB}: {e.message}") ⏎ }` |
| QUESTION_DOT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `db.execute_script(""" ⏎     """) ⏎ plant names = [ ⏎ ] ⏎ for name in names { ⏎     drop("{len(found)} {(fou...` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `db.execute_script(""" ⏎     """) ⏎ plant names = [ ⏎ ] ⏎ for name in names { ⏎     drop("{len(found)} {(fou...` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch impatient() { ⏎     try { ⏎         drop("{e.primary() == sqlite.BUSY}: {e.message}") ⏎     } ⏎ }` |
| EQ_EQ | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `db.execute_script(""" ⏎     """) ⏎ branch balances() -> str { ⏎     for row in db.query("SELECT name, balan...` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `fails(() => "{archive.untar(compress.gzip(bomb), limit: 99999)}")` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `fails(() => "{archive.unzip(archive.zip({"zeros": hex.decode("00").repeat(100000)}), limit: 1000)}")` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `fails(() => "{archive.unzip(archive.zip({"zeros": hex.decode("00").repeat(100000)}), limit: 1000)}")` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `fails(() => "{archive.unzip(archive.zip({"zeros": hex.decode("00").repeat(100000)}), limit: 1000)}")` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `fails(() => "{archive.untar(bomb, limit: 0)}")` |
| SLASH_SLASH | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{x} {y}: {q} {r} ({x // y} {x % y})", bigint.of(x).div(bigint.of(y)), bigint.of(x).mod(bigint.of(y)))...` |
| PERCENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{x} {y}: {q} {r} ({x // y} {x % y})", bigint.of(x).div(bigint.of(y)), bigint.of(x).mod(bigint.of(y)))...` |
| STAR | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..12000 { ⏎     words += "{i * 7919 % 1000} {["oak", "elm", "ash", "yew", "fir"][i % 5]} " ⏎     ...` |
| PERCENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..12000 { ⏎     words += "{i * 7919 % 1000} {["oak", "elm", "ash", "yew", "fir"][i % 5]} " ⏎     ...` |
| SLASH_SLASH | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..12000 { ⏎     noise += hex.decode("{x // 65536 % 256:0>2x}") ⏎     for format in ["gzip", "zlib...` |
| STAR | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..12000 { ⏎     block += hex.decode("{(i * 37 + 11) % 256:0>2x}") ⏎     for format in ["gzip", "z...` |
| PLUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..12000 { ⏎     block += hex.decode("{(i * 37 + 11) % 256:0>2x}") ⏎     for format in ["gzip", "z...` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..12000 { ⏎     for format in ["gzip", "zlib", "deflate"] { ⏎         for level in 0..10 { ⏎     ...` |
| MINUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..12000 { ⏎     for format in ["gzip", "zlib", "deflate"] { ⏎         for level in 0..10 { ⏎     ...` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `for i in 0..12000 { ⏎     for format in ["gzip", "zlib", "deflate"] { ⏎         for level in 0..10 { ⏎     ...` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{ini.stringify(none_at_all)}]", "[{ini.stringify({"": {:}})}]") ⏎ for broken in ["[open", "[]", "[  ...` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{ini.stringify(none_at_all)}]", "[{ini.stringify({"": {:}})}]") ⏎ for broken in ["[open", "[]", "[  ...` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("[{ini.stringify(none_at_all)}]", "[{ini.stringify({"": {:}})}]") ⏎ for broken in ["[open", "[]", "[  ...` |
| DOT_DOT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `io.write_err("local stamp: {len(stamped)} {stamped[4]}{stamped[7]}{stamped[10]}{stamped[13]}{stamped[16]} {...` |
| DOT_DOT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `io.write_err("utc stamp: {len(utc)} {utc[4]}{utc[7]}{utc[10]}{utc[13]}{utc[16]}{utc[19]} {utc[20..len(utc)]...` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("first: {{"a": 1, "b": 2}["a"]}")` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("first: {{"a": 1, "b": 2}["a"]}")` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("first: {{"a": 1, "b": 2}["a"]}")` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("\{x\} { {"k": 2}["k"] }")` |
| COLON | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("\{x\} { {"k": 2}["k"] }")` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("\{x\} { {"k": 2}["k"] }")` |
| FLOAT | number→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{0.5:.0} {1.5:.0} {2.5:.0} {3.5:.0} {-0.5:.0} {-2.5:.0}") ⏎ for x in [0.5, 1.5, 2.5, 0.125, 2.675, 12...` |
| MINUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{0.5:.0} {1.5:.0} {2.5:.0} {3.5:.0} {-0.5:.0} {-2.5:.0}") ⏎ for x in [0.5, 1.5, 2.5, 0.125, 2.675, 12...` |
| FLOAT | number→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{0.125:.2} {-0.125:.2} {0.375:.2} {1.25:.1}") ⏎ for x in [0.5, 1.5, 2.5, 0.125, 2.675, 1234.5678] { ⏎ }` |
| MINUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{0.125:.2} {-0.125:.2} {0.375:.2} {1.25:.1}") ⏎ for x in [0.5, 1.5, 2.5, 0.125, 2.675, 1234.5678] { ⏎ }` |
| FLOAT | number→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{2.675:.2} {1.005:.2} {0.1:.20}") ⏎ for x in [0.5, 1.5, 2.5, 0.125, 2.675, 1234.5678] { ⏎ }` |
| FLOAT | number→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{1.5:.0e} {25:.0e} {-250:.1e} {0.125:.1e}") ⏎ for x in [0.5, 1.5, 2.5, 0.125, 2.675, 1234.5678] { ⏎ }` |
| MINUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{1.5:.0e} {25:.0e} {-250:.1e} {0.125:.1e}") ⏎ for x in [0.5, 1.5, 2.5, 0.125, 2.675, 1234.5678] { ⏎ }` |
| FLOAT | number→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{2.5:.0f} {7:.2}") ⏎ for x in [0.5, 1.5, 2.5, 0.125, 2.675, 1234.5678] { ⏎ }` |
| MINUS | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{7:03}\|{-7:04}\|{0:03}\|{1234:03}\|{7:0}\|")` |
| SLASH | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `drop("{1.0 / 0.0:05}\|{-1.0 / 0.0:,}\|")` |
| SLASH_SLASH | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Money { ⏎     branch to_str() -> str => "{self.cents // 100}.{self.cents % 100:02}" ⏎     branch to_st...` |
| SLASH_SLASH | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `tree Money { ⏎     branch to_str_precision(precision: int) -> str { ⏎         if precision > 2 { ⏎         ...` |
| DOT_DOT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `branch against(head: str, after: str = "", sends: str = "") -> str { ⏎     plant t = spawn ((l: Listener) =...` |
| IF | keyword→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/ws", websocket.handler((ws) => { ⏎     try { ⏎         while got != none { ⏎             events.s...` |
| LBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/ws", websocket.handler((ws) => { ⏎     try { ⏎         while got != none { ⏎             events.s...` |
| RBRACE | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/ws", websocket.handler((ws) => { ⏎     try { ⏎         while got != none { ⏎             events.s...` |
| ELSE | keyword→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a | 30207c7a | `app.get("/ws", websocket.handler((ws) => { ⏎     try { ⏎         while got != none { ⏎             events.s...` |
| IDENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `plant nested = "first: {{"a": 1, "b": 2}["a"]} inner: {"x{name}y"}" ⏎ plant label = match count { ⏎ } ⏎ for...` |
| IDENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `"sum: {a + b:>5} map: {m["key"]} nested: {"inner {x}"}"` |
| IDENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `"outer {"inner {deep}"} done"` |
| IDENT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `branch against(head: str, after: str = "", sends: str = "") -> str { ⏎     plant t = spawn ((l: Listener) =...` |
| DOT | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `branch against(head: str, after: str = "", sends: str = "") -> str { ⏎     plant t = spawn ((l: Listener) =...` |
| LPAREN | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `branch against(head: str, after: str = "", sends: str = "") -> str { ⏎     plant t = spawn ((l: Listener) =...` |
| RPAREN | plain→string | 1 | 19294fdc, 4cede324, 4c71ec1b, 69e771cc, cee7bd0a, 30207c7a | **open** | `branch against(head: str, after: str = "", sends: str = "") -> str { ⏎     plant t = spawn ((l: Listener) =...` |

</details>

