/* Reference oracle: every token and comment of a Plumlang file, with byte spans.
 * Prints one line per item: "<offset> <length> <kind>", in source order. */
#include <stdio.h>
#include <stdlib.h>
#include "diag/diag.h"
#include "lexer/lexer.h"
#include "lexer/token.h"
#include "util/arena.h"
#include "util/intern.h"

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
    PlumCommentList comments = {0};
    plum_lex_comments(&source, &arena, &names, &diags, &tokens, &comments);
    static const char *ckind[] = {"COMMENT", "DOC_COMMENT", "BLOCK_COMMENT"};
    size_t c = 0;
    for (size_t i = 0; i < tokens.len; i++) {
        const PlumToken *t = &tokens.items[i];
        while (c < comments.len && comments.items[c].span.offset < t->span.offset) {
            const PlumComment *k = &comments.items[c++];
            printf("%u %u %s\n", k->span.offset, k->span.length, ckind[k->kind]);
        }
        if (t->span.length)
            printf("%u %u %s\n", t->span.offset, t->span.length, plum_token_kind_name(t->kind));
    }
    while (c < comments.len) {
        const PlumComment *k = &comments.items[c++];
        printf("%u %u %s\n", k->span.offset, k->span.length, ckind[k->kind]);
    }
    return diags.errors ? 1 : 0;
}
