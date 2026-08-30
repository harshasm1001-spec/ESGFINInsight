import api from "./api";



// =====================================
// INTEGRATED ESGFIN ENGINE
// =====================================


// Generate Integrated ESGFIN Assessment

export const generateIntegratedAssessment = async(
    companyId,
    documentId
)=>{

    const response = await api.post(

        `/integrated-analysis/${companyId}/generate?document_id=${documentId}`

    );


    return response.data;

};




// Get Integrated Assessment Result

export const getIntegratedAssessment = async(
    companyId
)=>{


    const response = await api.get(

        `/integrated-analysis/${companyId}`

    );


    return response.data;

};




// =====================================
// GAP ANALYSIS
// =====================================


// Get Integrated Gap Analysis

export const getGapAnalysis = async(
    companyId,
    documentId
)=>{


    const response = await api.get(

        `/integrated-gap/${companyId}?document_id=${documentId}`

    );


    return response.data;

};




// =====================================
// AI RECOMMENDATIONS
// =====================================


// Generate Recommendations

export const generateRecommendations = async(
    companyId
)=>{


    const response = await api.post(

        `/strategic-recommendation/${companyId}`

    );


    return response.data;

};




// Get Recommendations

export const getRecommendations = async(
    companyId
)=>{


    const response = await api.get(

        `/strategic-recommendation/${companyId}`

    );


    return response.data;

};




// =====================================
// RANKING
// =====================================


export const getCompanyRanking = async()=>{


    const response = await api.get(

        "/ranking/"

    );


    return response.data;

};



export const getCompanyRank = async(
    companyId
)=>{


    const response = await api.get(

        `/ranking/${companyId}`

    );


    return response.data;

};




// =====================================
// REPORTING
// =====================================


export const generateIntegratedReport = async(
    companyId,
    documentId
)=>{


    const response = await api.get(

        `/integrated-report/${companyId}?document_id=${documentId}`

    );


    return response.data;

};



export const getIntegratedReport = async(
    companyId,
    documentId
)=>{


    const response = await api.get(

        `/integrated-report/${companyId}?document_id=${documentId}`

    );


    return response.data;

};