/* Reference oracle: every token and comment of a Plumlang file, with byte spans.
 * Prints one line per item: "<offset> <length> <kind>", in source order. */
#include <stdio.h>
#include <stdlib.h>
#include "diag/diag.h"
#include "lexer/lexer.h"
#include "lexer/token.h"
#include "util/arena.h"
#include "util/intern.h"

#ifndef NO_COMMENTS
/* The comment's kind, from its text: older lexers don't record it. */
static const char *comment_kind(const char *text, const PlumComment *k) {
    const char *p = text + k->span.offset;
    if (k->span.length >= 2 && p[1] == '[') return "BLOCK_COMMENT";
    if (k->span.length >= 2 && p[1] == '#' && !(k->span.length >= 3 && p[2] == '#')) return "DOC_COMMENT";
    return "COMMENT";
}

#endif

static char *slurp(const char *path, size_t *len) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    char *buf = malloc((size_t)n + 1);
    if (fread(buf, 1, (size_t)n, f) != (size_t)n) { fclose(f); free(buf); return NULL; }
    buf[n] = 0;
    fclose(f);
    *len = (size_t)n;
    return buf;
}

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "usage: oracle FILE\n"); return 2; }
    size_t len;
    char *text = slurp(argv[1], &len);
    if (!text) { perror(argv[1]); return 2; }
    PlumSource source = {argv[1], text, len};
    PlumArena arena;
    plum_arena_init(&arena);
    PlumInterner names;
    plum_interner_init(&names);
    PlumDiagList diags = {0};
    PlumTokenList tokens = {0};
#ifdef NO_COMMENTS
    plum_lex(&source, &arena, &names, &diags, &tokens);
    size_t at = 0; /* bytes before `at` are accounted for */
    for (size_t i = 0; i < tokens.len; i++) {
        const PlumToken *t = &tokens.items[i];
        for (size_t j = at; j < t->span.offset; j++) {
            if (text[j] == '#') { /* a comment runs to the end of its line */
                size_t e = j;
                while (e < t->span.offset && text[e] != '\n') e++;
                printf("%zu %zu COMMENT\n", j, e - j);
                j = e;
            }
        }
        if (t->span.length) printf("%u %u %s\n", t->span.offset, t->span.length, plum_token_kind_name(t->kind));
        at = t->span.offset + t->span.length;
    }
    return diags.errors ? 1 : 0;
#else
    PlumCommentList comments = {0};
    plum_lex_comments(&source, &arena, &names, &diags, &tokens, &comments);
        size_t c = 0;
    for (size_t i = 0; i < tokens.len; i++) {
        const PlumToken *t = &tokens.items[i];
        while (c < comments.len && comments.items[c].span.offset < t->span.offset) {
            const PlumComment *k = &comments.items[c++];
            printf("%u %u %s\n", k->span.offset, k->span.length, comment_kind(text, k));
        }
        if (t->span.length)
            printf("%u %u %s\n", t->span.offset, t->span.length, plum_token_kind_name(t->kind));
    }
    while (c < comments.len) {
        const PlumComment *k = &comments.items[c++];
        printf("%u %u %s\n", k->span.offset, k->span.length, comment_kind(text, k));
    }
    return diags.errors ? 1 : 0;
#endif
}
