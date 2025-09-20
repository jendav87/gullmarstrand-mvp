import React, { useEffect, useState } from 'react';
import {
  Container,
  Typography,
  Grid,
  Card,
  CardContent,
  CardActionArea,
  Breadcrumbs,
  Link,
  CircularProgress,
  Box
} from '@mui/material';
import { Link as RouterLink, useParams } from 'react-router-dom';
import { Category, getCategories } from '../api/categories';

const CategoriesPage: React.FC = () => {
  const [categories, setCategories] = useState<Category[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const { slug } = useParams();

  useEffect(() => {
    let isMounted = true;

    const fetchCategories = async () => {
      try {
        setLoading(true);
        const data = await getCategories();
        if (isMounted) {
          setCategories(data);
        }
      } catch (err) {
        if (isMounted) {
          setError(err instanceof Error ? err.message : 'An error occurred');
        }
      } finally {
        if (isMounted) {
          setLoading(false);
        }
      }
    };

    fetchCategories();

    return () => {
      isMounted = false;
    };
  }, [slug]);

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" m={4}>
        <CircularProgress />
      </Box>
    );
  }

  if (error) {
    return (
      <Box m={4}>
        <Typography color="error">{error}</Typography>
      </Box>
    );
  }

  return (
    <Container maxWidth="lg" sx={{ mt: 4, mb: 4 }}>
      <Breadcrumbs aria-label="breadcrumb" sx={{ mb: 3 }}>
        <Link component={RouterLink} to="/categories" color="inherit">
          Categories
        </Link>
        {slug && (
          <Typography color="text.primary">
            {categories.find(c => c.slug === slug)?.name || slug}
          </Typography>
        )}
      </Breadcrumbs>

      <Typography variant="h4" gutterBottom>
        {slug 
          ? `${categories.find(c => c.slug === slug)?.name || 'Category'}`
          : 'Browse Categories'
        }
      </Typography>

      <Grid container spacing={3}>
        {(slug 
          ? categories.find(c => c.slug === slug)?.children || []
          : categories
        ).map((category) => (
          <Grid item xs={12} sm={6} md={4} key={category.id}>
            <Card>
              <CardActionArea component={RouterLink} to={`/categories/${category.slug}`}>
                <CardContent>
                  {category.icon && (
                    <Box sx={{ mb: 2, fontSize: '2rem' }}>
                      {category.icon}
                    </Box>
                  )}
                  <Typography variant="h6" component="div">
                    {category.name || 'Unnamed Category'}
                  </Typography>
                  {category.children && category.children.length > 0 && (
                    <Typography variant="body2" color="text.secondary">
                      {category.children.length} subcategorie{category.children.length === 1 ? '' : 's'}
                    </Typography>
                  )}
                </CardContent>
              </CardActionArea>
            </Card>
          </Grid>
        ))}
        {categories.length === 0 && (
          <Grid item xs={12}>
            <Typography variant="body1" color="text.secondary" align="center">
              No categories found
            </Typography>
          </Grid>
        )}
      </Grid>
    </Container>
  );
};

export default CategoriesPage;