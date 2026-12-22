"""Python EMULATION of `bower install`: copies the jQuery 1.11.1 file kept in tools/qa/fixtures/ (official code.jquery.com download, SHA-256 in
docs/modernization/DEPENDENCY_INVENTORY.md) to web/bower_components/jquery/dist/jquery.min.js, where bower.json + .bowerrc would put it.
It checks that bower.json asks for jquery 1.11.1 and .bowerrc points at web/bower_components. It is NOT Bower and does not test the registry."""
import io, json, os, shutil
DESCRIPTION = 'Python emulation of bower install (jQuery 1.11.1 copied from a hashed fixture)'
NOOP_OK = False


def build(root):
    b = json.loads(io.open(os.path.join(root, 'bower.json'), encoding='utf-8').read())
    rc = json.loads(io.open(os.path.join(root, '.bowerrc'), encoding='utf-8').read())
    if b['dependencies'].get('jquery') != '1.11.1' or rc.get('directory') != 'web/bower_components':
        return False
    dest = os.path.join(root, rc['directory'], 'jquery', 'dist')
    os.makedirs(dest, exist_ok=True)
    shutil.copy(os.path.join(root, 'tools', 'qa', 'fixtures', 'jquery-1.11.1.min.js'), os.path.join(dest, 'jquery.min.js'))
    return True


def clean(root):
    shutil.rmtree(os.path.join(root, 'web', 'bower_components'), ignore_errors=True)
