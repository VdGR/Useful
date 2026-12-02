# markitdown loop

1. everything that needs to be converted needs to be in source folder

## ps
```
$sourceFolders = Get-ChildItem -LiteralPath . -Directory -Recurse -Filter 'source'

foreach ($source in $sourceFolders) {
    $converted = Join-Path $source.Parent.FullName 'converted'
    New-Item -ItemType Directory -Path $converted -Force | Out-Null

    foreach ($file in (Get-ChildItem -LiteralPath $source.FullName -File)) {
        $output = Join-Path $converted ($file.Name + '.md')
        & markitdown $file.FullName -o $output
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "Couldn't convert: $($file.FullName)"
        }
    }
}
```
## bash
```
(
  shopt -s nullglob dotglob
  find . -type d -name source -print0 |
    while IFS= read -r -d '' src; do
      dest="$(dirname "$src")/converted"
      mkdir -p -- "$dest" || continue

      for file in "$src"/*; do
        [[ -f "$file" ]] || continue
        markitdown "$file" -o "$dest/${file##*/}.md" ||
          printf 'Could not convert: %s\n' "$file" >&2
      done
    done
)
```
