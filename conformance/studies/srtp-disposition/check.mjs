import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {schemaProgram,evaluateGraph} from '../../runner/srtp-graph.mjs';
import {localDiagnostics,bindingDiagnostics} from '../../runner/srtp-disposition.mjs';
const read=p=>JSON.parse(readFileSync(p,'utf8'));
const ajv=schemaProgram();
const schema=ajv.getSchema('https://github.com/Odenknight/gkos-standard/schemas/provisional/science/scientific-trace-manifest.draft.schema.json');
const matrix=read('../../provisional-requirements/version-compatibility.matrix.json');
let complete=0,partial=0,extended=0,matchedFalseClaims=0;
for (const path of process.argv.slice(2)) {
  const p=read(path);
  assert.deepEqual(evaluateGraph(p,matrix),[]);
  if(p.results.length){
    assert(schema(p),path+JSON.stringify(schema.errors));
    complete++;
    const r=p.results[0];
    if(r.extensions){
      assert.deepEqual(localDiagnostics(r,ajv),[]);
      // Exercise actual bindings without supplying a self-reference as trusted ground truth.
      assert.deepEqual(bindingDiagnostics(r,p,null),['review-required']);
      if (path.endsWith('00-correction-C.json') || path.endsWith('01-correction-C.json')) {
        // The provisional reference repeats the false V1 sentence verbatim.
        assert.deepEqual(bindingDiagnostics(r,p,structuredClone(r)),[]);
        matchedFalseClaims++;
      }
      extended++;
    }
  } else {
    assert(!schema(p));
    assert.deepEqual(schema.errors.map(e=>[e.instancePath,e.keyword]),[['/results','minItems']]);
    partial++;
  }
  p.artifacts[0].registered_source_digest='sha256:tampered';
  assert(evaluateGraph(p,matrix).some(e=>e.code==='SRTP-ARTIFACT-001'));
}
assert.equal(matchedFalseClaims,2);
console.log(JSON.stringify({complete,partial,extended,tamper_rejections:complete+partial}));
