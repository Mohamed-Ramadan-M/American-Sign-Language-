import { 
  predictFromBase64 as aslPredictFromBase64,
  testAPIConnection as aslTestAPIConnection,
  checkAPIHealth as aslCheckAPIHealth
} from './aslDetectionService';

import { 
  predictFromBase64 as aToFPredictFromBase64,
  testAPIConnection as aToFTestAPIConnection,
  checkAPIHealth as aToFCheckAPIHealth
} from './aToFApiService';

import { 
  predictFromBase64 as qToUPredictFromBase64,
  testAPIConnection as qToUTestAPIConnection,
  checkAPIHealth as qToUCheckAPIHealth
} from './qToUApiService';

import { 
  predictFromBase64 as lToPPredictFromBase64,
  testAPIConnection as lToPTestAPIConnection,
  checkAPIHealth as lToPCheckAPIHealth
} from './lToPApiService';

export * from './dictionaryService';
export * from './apiService';

// Re-export with new names
export {
  aslPredictFromBase64,
  aslTestAPIConnection,
  aslCheckAPIHealth,
  aToFPredictFromBase64,
  aToFTestAPIConnection,
  aToFCheckAPIHealth,
  qToUPredictFromBase64,
  qToUTestAPIConnection,
  qToUCheckAPIHealth,
  lToPPredictFromBase64,
  lToPTestAPIConnection,
  lToPCheckAPIHealth
}; 