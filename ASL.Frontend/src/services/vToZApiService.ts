/**
 * V-to-Z ASL Detection Service
 * Connects to the specialized V-to-Z Recognition API
 */

const V_TO_Z_API_URL = 'http://localhost:8005';

export interface VToZDetectionResponse {
  sign: string;
  confidence: number;
  landmarks: Array<{
    x: number;
    y: number;
    z: number;
    index: number;
  }>;
  has_hand: boolean;
  is_v_to_z: boolean;
}

export const predictFromBase64 = async (base64Image: string): Promise<VToZDetectionResponse> => {
  try {
    console.log('Sending detection request to V-to-Z API:', V_TO_Z_API_URL + '/predict/base64');
    
    const response = await fetch(`${V_TO_Z_API_URL}/predict/base64`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ image: base64Image }),
    });
    
    if (!response.ok) {
      console.error('V-to-Z API returned error status:', response.status);
      throw new Error(`API error: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('API response:', result);
    return result;
  } catch (error) {
    console.error('Error during V-to-Z detection:', error);
    throw error;
  }
};

export const testAPIConnection = async (): Promise<boolean> => {
  try {
    console.log('Testing V-to-Z API connection...');
    const response = await fetch(`${V_TO_Z_API_URL}/health`);
    const data = await response.json();
    console.log('V-to-Z API health check successful:', data);
    return true;
  } catch (error) {
    console.error('V-to-Z API connection test failed:', error);
    return false;
  }
};

export const checkAPIHealth = async (): Promise<{ status: string; model_loaded: boolean }> => {
  try {
    console.log('Checking V-to-Z API health...');
    const response = await fetch(`${V_TO_Z_API_URL}/health`);
    
    if (!response.ok) {
      console.error('V-to-Z Health check failed with status:', response.status);
      throw new Error(`API error: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('V-to-Z Health check result:', result);
    return result;
  } catch (error) {
    console.error('Error checking V-to-Z API health:', error);
    throw error;
  }
}; 