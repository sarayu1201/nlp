import axios from 'axios';

const API_URL = '';

export const api = {
  generateExam: async (topic, num) => {
    const response = await axios.get(`${API_URL}/admin/generate_exam`, {
      params: { 
        topic, 
        qtype: "mcq", 
        bloom: "understand", 
        num 
      }
    });
    return response.data;
  },
  
  submitExam: async (exam_id, student_id, answers) => {
    const response = await axios.post(`${API_URL}/evaluate/submit-exam`, {
      exam_id,
      student_id,
      answers
    });
    return response.data;
  }
};
