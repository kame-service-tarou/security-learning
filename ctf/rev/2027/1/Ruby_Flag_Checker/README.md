# writeup
```ruby
require 'prime';
print "flag> ";
puts(Prime::Generator23.new.take(23).zip(STDIN.read(23).bytes).map{|x,y|x^y}.pack("C*")=="Coufhlj@bixm|UF\\JCjP^P<"?"Correct!":"Incorrect!")
```
1行目Rubyの標準ライブラリ`prime`を読み込みます。

`prime::Generator23.new.take(23)`2,3の倍数以外の整数を順番に生成する。

`.take(23)`で、その先頭から23個を配列として取り出します。

`STDIN.read(23).bytes`

標準入力から23バイトを読み込み各文字をバイト値に変換する。

`.map {|x, y| x^y}`

各ペアの`x`と`y`のXORを計算し、新しい配列を作る。

