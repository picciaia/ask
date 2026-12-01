$request = $args -join ' '
$startupPath = Split-Path -Parent $MyInvocation.MyCommand.Path
python $startupPath\ask.py --request $request