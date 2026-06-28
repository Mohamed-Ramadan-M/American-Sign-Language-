/**
 * Q-to-U ASL Detection Service
 * Connects to the specialized Q-to-U Recognition API
 */

const Q_TO_U_API_URL = 'http://localhost:8004';

export interface QToUDetectionResponse {
  sign: string;
  confidence: number;
  landmarks: Array<{
    x: number;
    y: number;
    z: number;
    index: number;
  }>;
  has_hand: boolean;
  is_q_to_u: boolean;
}

export const predictFromBase64 = async (base64Image: string): Promise<QToUDetectionResponse> => {
  try {
    console.log('Sending detection request to Q-to-U API:', Q_TO_U_API_URL + '/predict/base64');
    
    const response = await fetch(`${Q_TO_U_API_URL}/predict/base64`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ image: base64Image }),
    });
    
    if (!response.ok) {
      console.error('Q-to-U API returned error status:', response.status);
      throw new Error(`API error: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('API response:', result);
    return result;
  } catch (error) {
    console.error('Error during Q-to-U detection:', error);
    throw error;
  }
};

export const testAPIConnection = async (): Promise<boolean> => {
  try {
    console.log('Testing Q-to-U API connection...');
    const response = await fetch(`${Q_TO_U_API_URL}/health`);
    const data = await response.json();
    console.log('Q-to-U API health check successful:', data);
    return true;
  } catch (error) {
    console.error('Q-to-U API connection test failed:', error);
    return false;
  }
};

export const checkAPIHealth = async (): Promise<{ status: string; model_loaded: boolean }> => {
  try {
    console.log('Checking Q-to-U API health...');
    const response = await fetch(`${Q_TO_U_API_URL}/health`);
    
    if (!response.ok) {
      console.error('Q-to-U Health check failed with status:', response.status);
      throw new Error(`API error: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('Q-to-U Health check result:', result);
    return result;
  } catch (error) {
    console.error('Error checking Q-to-U API health:', error);
    throw error;
  }
}; 