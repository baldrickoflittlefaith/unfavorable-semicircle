r=$1; n=$(echo $r|tr / _); d=trees/$n; [ -s trees/$n.txt ] && exit
GIT_TERMINAL_PROMPT=0 timeout 100 git -c credential.helper= -c core.hooksPath=/dev/null clone -q --bare --depth 1 --filter=blob:none https://github.com/$r $d 2>/dev/null && git --git-dir=$d ls-tree -r HEAD | sed "s#^#$r\t#" > trees/$n.txt; rm -rf $d
