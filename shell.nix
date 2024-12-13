# With nix enabled run `nix-shell --command zsh` to enter the shell (in case of zsh)
let
  pkgs = import <nixpkgs> {};
in
pkgs.mkShell {
  packages = with pkgs; [ uv ];
}
