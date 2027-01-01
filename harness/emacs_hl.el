;;; emacs_hl.el --- Emacs backend for the highlighter harness  -*- lexical-binding: t -*-
;; Usage: emacs --batch -Q -l PLUM-MODE.el -l emacs_hl.el PATHS-FILE
;; Prints, per file, one JSON line {"file": ..., "spans": [[byteStart, byteEnd, "face face"], ...]}.

(require 'json)

(defun hl--faces (pos)
  (let ((f (get-text-property pos 'face)))
    (mapconcat #'symbol-name (if (listp f) f (list f)) " ")))

(defun hl--file (file)
  (with-temp-buffer
    (set-buffer-multibyte t)
    (let ((coding-system-for-read 'utf-8-unix))
      (insert-file-contents file))
    (plum-mode)
    (font-lock-ensure)
    (let ((spans '()) (pos (point-min)))
      (while (< pos (point-max))
        (let* ((next (or (next-single-property-change pos 'face nil (point-max)) (point-max)))
               (faces (hl--faces pos)))
          (unless (string= faces "nil")
            (push (vector (1- (position-bytes pos)) (1- (position-bytes next)) faces) spans))
          (setq pos next)))
      (princ (json-encode `((file . ,file) (spans . ,(vconcat (nreverse spans))))))
      (terpri))))

(let ((paths (with-temp-buffer
               (insert-file-contents (car command-line-args-left))
               (split-string (buffer-string) "\n" t))))
  (dolist (f paths) (hl--file f)))
(setq command-line-args-left nil)
