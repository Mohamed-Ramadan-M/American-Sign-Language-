/**
 * L-to-P ASL Detection Service
 * Connects to the specialized L-to-P Recognition API
 */

const L_TO_P_API_URL = 'http://localhost:8003';

export interface LToPDetectionResponse {
  sign: string;
  confidence: number;
  landmarks: Array<{
    x: number;
    y: number;
    z: number;
    index: number;
  }>;
  has_hand: boolean;
  is_l_to_p: boolean;
}

export const predictFromBase64 = async (base64Image: string): Promise<LToPDetectionResponse> => {
  try {
    console.log('Sending detection request to L-to-P API:', L_TO_P_API_URL + '/predict/base64');
    
    const response = await fetch(`${L_TO_P_API_URL}/predict/base64`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ image: base64Image }),
    });
    
    if (!response.ok) {
      console.error('L-to-P API returned error status:', response.status);
      throw new Error(`API error: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('API response:', result);
    return result;
  } catch (error) {
    console.error('Error during L-to-P detection:', error);
    throw error;
  }
};

export const testAPIConnection = async (): Promise<boolean> => {
  try {
    console.log('Testing L-to-P API connection...');
    const response = await fetch(`${L_TO_P_API_URL}/health`);
    const data = await response.json();
    console.log('L-to-P API health check successful:', data);
    return true;
  } catch (error) {
    console.error('L-to-P API connection test failed:', error);
    return false;
  }
};

export const checkAPIHealth = async (): Promise<{ status: string; model_loaded: boolean }> => {
  try {
    console.log('Checking L-to-P API health...');
    const response = await fetch(`${L_TO_P_API_URL}/health`);
    
    if (!response.ok) {
      console.error('L-to-P Health check failed with status:', response.status);
      throw new Error(`API error: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('L-to-P Health check result:', result);
    return result;
  } catch (error) {
    console.error('Error checking L-to-P API health:', error);
    throw error;
  }
};