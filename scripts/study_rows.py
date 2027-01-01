"""Select a few columns in the two pinned, local study workbooks."""
from hashlib import sha256
from io import BytesIO
from xml.etree import ElementTree
from zipfile import ZipFile


def study_rows(path, digest, *, sheet, rows, columns):
    """The two source versions store text in sharedStrings and numbers in v."""
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError('Different workbook. Verify the cited source and version first.')
    with ZipFile(BytesIO(data)) as book:
        shared = [''.join(s.itertext()) for s in ElementTree.fromstring(book.read('xl/sharedStrings.xml'))]
        xml = ElementTree.fromstring(book.read(f'xl/worksheets/sheet{sheet}.xml'))
    for row in xml.iterfind('.//{*}row'):
        if int(row.get('r')) not in rows:
            continue
        record = {}
        for cell in row.findall('{*}c'):
            col = cell.get('r').rstrip('0123456789')
            value = cell.findtext('{*}v')
            if col in columns and value:
                record[col] = shared[int(value)] if cell.get('t') == 's' else float(value)
        yield record
