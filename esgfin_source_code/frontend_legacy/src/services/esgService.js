import api from "./api";



// =====================================
// ESG SCORE
// =====================================


// Generate / Get ESG Score

export const getESGScore = async(documentId)=>{


    const response = await api.post(

        `/esg-score/${documentId}`

    );


    return response.data;


};