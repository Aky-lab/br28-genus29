"""Read the primitive generator entries from John Cremona's allgens tables."""
import subprocess
wanted={'2304 p 1':'[3:9:1]','9600 bn 1':'[2:5:1]','28800 bn 1':'[-1:27:1]',
        '660 b 1':'[1:3:1]','31680 cj 1':'[1:45:1]','52800 do 1':'[13:30:1]',
        '79200 en 2':'[-36:68:1]','158400 jl 1':'[-158:79:8]'}
cache={}
sha='6fedd3ab463a70e52061ebc0b04832ad19fd2e01'
print('ecdata',sha)
for label,point in wanted.items():
    base=int(label.split()[0])//10000*10000
    if base not in cache:
        url=f'https://raw.githubusercontent.com/JohnCremona/ecdata/{sha}/allgens/allgens.{base:05}-{base+9999:05}'
        cache[base]=subprocess.check_output(['curl','-fsSL',url]).decode().splitlines()
    row,=[s for s in cache[base] if s.startswith(label+' ')]
    assert row.split()[4]=='1' and row.split()[6]==point, row
    print(row)

