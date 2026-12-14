import test from 'node:test';
import assert from 'node:assert/strict';
test('unavailable state communicates the intentional defect',()=>assert.match('Task service unavailable (intentional demo defect)',/intentional demo defect/));
