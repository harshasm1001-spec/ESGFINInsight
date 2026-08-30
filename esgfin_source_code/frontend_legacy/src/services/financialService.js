import api from "./api";




// =====================================
// FINANCIAL ANALYSIS ENGINE
// =====================================



// Start Financial Analysis

export const startFinancialAnalysis = async(companyId)=>{


    const response = await api.post(

        `/financial-analysis/${companyId}/start`

    );


    return response.data;


};









// =====================================
// FINANCIAL RATIOS
// =====================================



// Calculate Financial Ratios

export const calculateFinancialRatios = async(companyId)=>{


    const response = await api.post(

        `/financial-analysis/${companyId}/calculate-ratios`

    );


    return response.data;


};











// Get Financial Analysis Result

export const getFinancialAnalysis = async(companyId)=>{


    const response = await api.post(

        `/financial-analysis/${companyId}/start`

    );


    return response.data;


};











// =====================================
// FINANCIAL SCORE
// =====================================



// Generate Financial Compliance Score

export const generateFinancialScore = async(companyId)=>{


    const response = await api.post(

        `/financial-analysis/${companyId}/calculate-score`

    );


    return response.data;


};











// Get Financial Score

export const getFinancialScore = async(companyId)=>{


    const response = await api.post(

        `/financial-analysis/${companyId}/calculate-score`

    );


    return response.data;


};











// =====================================
// FINANCIAL VERIFICATION
// =====================================



// Get Financial Verification Status

export const getFinancialVerification = async(companyId)=>{


    const response = await api.get(

        `/financial-verification/${companyId}`

    );


    return response.data;


};











// Approve Financial Assessment

export const approveFinancial = async(companyId)=>{


    const response = await api.put(

        `/financial-verification/${companyId}/approve`

    );


    return response.data;


};











// Reject Financial Assessment

export const rejectFinancial = async(companyId)=>{


    const response = await api.put(

        `/financial-verification/${companyId}/reject`

    );


    return response.data;


};